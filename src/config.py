import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "poaching_alerts.db")
ALERT_DIR = os.path.join(BASE_DIR, "static", "alerts")
MODEL_PATH = os.path.join(BASE_DIR, "models", "best.pt")

# Inference & Spatial Rules
CONFIDENCE_THRESHOLD = 0.40
RESTRICTED_ZONE = [0.0, 0.0, 1.0, 1.0]  # [x_min, y_min, x_max, y_max] normalized

# Target Threat Classes from Roboflow v8 Dataset
CRITICAL_THREATS = ["Hunter", "Rifle", "Pistol", "Knife", "X-Bow", "Rope"]
VEHICLE_THREATS = ["Jeep", "Car", "Truck", "Van", "Bike", "Helicopter"]
EQUIPMENT_THREATS = ["Binocular"]

ALL_THREAT_CLASSES = set(CRITICAL_THREATS + VEHICLE_THREATS + EQUIPMENT_THREATS)

# Discord Integration
# Paste your Discord Webhook URL below or set it via system environment variable
DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL", "")