import cv2
import os
import uuid
import time
import requests
import json
from datetime import datetime
from ultralytics import YOLO
import src.config as config
from src.database import log_incident

class IntrusionDetector:
    def __init__(self):
        weights = config.MODEL_PATH if os.path.exists(config.MODEL_PATH) else "yolov8n.pt"
        self.model = YOLO(weights)
        os.makedirs(config.ALERT_DIR, exist_ok=True)
        self.last_alert_time = 0
        self.alert_cooldown = 4  # Seconds cooldown between webhook triggers

    def is_in_zone(self, box, frame_shape):
        """Calculates whether the detected object center resides within the active virtual zone."""
        h, w, _ = frame_shape
        x1, y1, x2, y2 = box
        cx, cy = (x1 + x2) / 2.0 / w, (y1 + y2) / 2.0 / h
        zx1, zy1, zx2, zy2 = config.RESTRICTED_ZONE
        return zx1 <= cx <= zx2 and zy1 <= cy <= zy2

    def send_discord_alert(self, threat: str, conf: float, zone: str, image_path: str):
        """Dispatches an embed notification with the attached threat snapshot to Discord."""
        webhook_url = config.DISCORD_WEBHOOK_URL
        if not webhook_url or not webhook_url.startswith("https://discord.com/api/webhooks/"):
            return

        payload = {
            "username": "Vanguard Defense Grid",
            "avatar_url": "https://cdn-icons-png.flaticon.com/512/2991/2991195.png",
            "embeds": [{
                "title": f"🚨 INTRUSION ALERT: {threat.upper()} DETECTED",
                "description": f"An unauthorized **{threat}** event was registered by the AI surveillance system.",
                "color": 15158332 if threat in config.CRITICAL_THREATS else 16753920,
                "fields": [
                    {"name": "Threat Class", "value": threat, "inline": True},
                    {"name": "Confidence", "value": f"{conf * 100:.1f}%", "inline": True},
                    {"name": "Sector", "value": zone, "inline": True},
                    {"name": "Timestamp", "value": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "inline": False}
                ],
                "footer": {"text": "Vanguard AI Autonomous Wildlife Grid"}
            }]
        }

        try:
            with open(image_path, "rb") as img_file:
                requests.post(
                    webhook_url,
                    data={"payload_json": json.dumps(payload)},
                    files={"file": (os.path.basename(image_path), img_file, "image/jpeg")},
                    timeout=5
                )
        except Exception as e:
            print(f"[ERROR] Discord Webhook Failed: {e}")

    def process_frame(self, frame):
        """Performs multi-class object detection, bounding box overlay, and threat triage."""
        results = self.model(frame, conf=config.CONFIDENCE_THRESHOLD, verbose=False)[0]
        intrusion_detected = False
        detected_threats = []

        for box in results.boxes:
            cls_id = int(box.cls[0])
            label = self.model.names[cls_id]
            conf = float(box.conf[0])
            coords = box.xyxy[0].tolist()
            x1, y1, x2, y2 = map(int, coords)

            if label in config.ALL_THREAT_CLASSES and self.is_in_zone(coords, frame.shape):
                intrusion_detected = True
                detected_threats.append((label, conf))
                
                # Red for weapons/hunters, Orange for vehicles
                color = (0, 0, 255) if label in config.CRITICAL_THREATS else (0, 140, 255)
                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
                cv2.putText(
                    frame, f"ALERT: {label} ({conf:.2f})", 
                    (x1, max(y1 - 10, 15)), cv2.FONT_HERSHEY_SIMPLEX, 0.55, color, 2
                )
            else:
                # Fauna monitoring (Green)
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 1)
                cv2.putText(
                    frame, f"{label} ({conf:.2f})", 
                    (x1, max(y1 - 5, 12)), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 0), 1
                )

        # Trigger Incident Logging & Discord Dispatch
        if intrusion_detected:
            now = time.time()
            snapshot_name = f"alert_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:6]}.jpg"
            save_path = os.path.join(config.ALERT_DIR, snapshot_name)
            cv2.imwrite(save_path, frame)
            
            top_threat, top_conf = detected_threats[0]
            log_incident(top_threat, top_conf, "Zone-1 Core Boundary", save_path)

            if now - self.last_alert_time > self.alert_cooldown:
                self.send_discord_alert(top_threat, top_conf, "Zone-1 Core Boundary", save_path)
                self.last_alert_time = now

        return frame, intrusion_detected