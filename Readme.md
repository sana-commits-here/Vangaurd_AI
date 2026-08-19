```markdown
# 🛡️ Vanguard AI: Wildlife Poaching Prevention & Intrusion Detection System

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.6.0%2Bcu124-EE4C2C.svg?logo=pytorch&logoColor=white)](https://pytorch.org/)
[![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-00FFFF.svg)](https://docs.ultralytics.com/)
[![Streamlit](https://img.shields.io/badge/Dashboard-Streamlit-FF4B4B.svg?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![CUDA](https://img.shields.io/badge/Inference-NVIDIA%20CUDA%2012.7-76B900.svg?logo=nvidia&logoColor=white)](https://developer.nvidia.com/cuda-toolkit)

An edge-native, real-time computer vision system built to safeguard endangered wildlife, track mega-fauna, and prevent poaching incidents. The platform uses a fine-tuned **YOLOv8** model across 72 discrete classes (covering poachers, weapons, vehicles, and wildlife) with automated **Discord webhook alerts** and an interactive **Cyber-Agritech Glassmorphism monitoring dashboard**.

---

## 📌 Features

- **Multi-Modal Detection Pipeline:** Process high-resolution static images (`.jpg`, `.png`), video files (`.mp4`, `.avi`), and live camera streams.
- **72-Class Fine-Grained Detection:** Classifies poachers (`Hunter`), weapons (`Rifle`, `Pistol`, `Knife`, `X-Bow`, `Rope`), unauthorized vehicles (`Jeep`, `Car`, `Truck`, `Van`), and native wildlife.
- **Hardware-Accelerated Edge Inference:** Uses FP16 Automatic Mixed Precision (AMP) on NVIDIA CUDA for low-latency inference (~4.6ms on RTX 2050).
- **Automated Discord Webhook Alerts:** Dispatches threat embeds with attached intrusion snapshots and sector timestamps to Discord channels with a cooldown mechanism.
- **Incident Registry & SQLite Logging:** Logs all detected threats, confidence scores, timestamps, and cropped snapshots locally in `poaching_alerts.db`.
- **Interactive Multi-Page UI:** Streamlit interface with CSS fade/scale animations, floating navigation bar, and Plotly telemetry charts.

---

## 🏗️ System Architecture

```text
wildlife-intrusion-system/
├── data/
│   ├── raw/                 # Downloaded dataset (train, valid, test splits & data.yaml)
│   └── processed/           # Filtered / transformed data
├── models/
│   └── best.pt              # Fine-tuned YOLOv8 custom weights
├── static/
│   └── alerts/              # Cropped evidence snapshots from triggered detections
├── src/
│   ├── config.py            # Global configs, confidence gates, threat classes, webhook URLs
│   ├── database.py          # SQLite database schema and logging logic
│   ├── detector.py          # YOLO inference, spatial logic, and Discord dispatcher
│   └── train.py             # GPU training pipeline with FP16 AMP & dynamic weight export
├── app.py                   # Multi-page Streamlit dashboard (Home, Predictor, Analytics, About)
├── requirements.txt         # Project dependencies
└── README.md

```

---

## ⚙️ Hardware & Software Requirements

* **OS:** Windows 10 / 11 or Linux
* **Python:** 3.10+
* **GPU (Recommended):** NVIDIA GPU with CUDA 12.4+ support (e.g., RTX 2050 / RTX 3060 / GTX 1650)
* **VRAM:** Minimum 4 GB VRAM for training and real-time streaming

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone [https://github.com/your-username/wildlife-intrusion-system.git](https://github.com/your-username/wildlife-intrusion-system.git)
cd wildlife-intrusion-system

```

### 2. Set Up Virtual Environment & Dependencies

```powershell
# Create and activate virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install CUDA-enabled PyTorch (CUDA 12.4 build)
pip install torch torchvision torchaudio --index-url [https://download.pytorch.org/whl/cu124](https://download.pytorch.org/whl/cu124)

# Install remaining dependencies
pip install -r requirements.txt

```

### 3. Verify CUDA Availability

```powershell
python -c "import torch; print('CUDA Available:', torch.cuda.is_available()); print('Device:', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU')"

```

---

## 📦 Dataset Preparation

This project uses the **Wildlife Monitoring and Poaching Detection** dataset (72 classes) from Roboflow Universe.

1. Download the dataset in **YOLOv8** format into `data/raw/`.
2. Ensure your `data/raw/data.yaml` matches the following paths:

```yaml
path: data/raw
train: train/images
val: valid/images
test: test/images

nc: 72
names: ['Antelope', 'Badger', 'Bat', 'Bear', 'Bike', 'Binocular', 'Bison', 'Boar', 'Car', 'Cheetah', 'Chimpanzee', 'Coyote', 'Deer', 'Dog', 'Donkey', 'Duck', 'Eagle', 'Elephant', 'Flamingo', 'Fox', 'Giraffe', 'Goat', 'Goose', 'Gorilla', 'Hare', 'Hedgehog', 'Helicopter', 'Hippopotamus', 'Hornbill', 'Horse', 'Humming Bird', 'Hunter', 'Hyena', 'Jeep', 'Kangaroo', 'Knife', 'Koala', 'Leopard', 'Lion', 'Lizard', 'Mouse', 'Okapi', 'Orangutan', 'Otter', 'Owl', 'Ox', 'Panda', 'Parrot', 'Pig', 'Pigeon', 'Pistol', 'Porcupine', 'Possum', 'Raccoon', 'Reindeer', 'Rifle', 'Rinoceros', 'Rope', 'Sandpiper', 'Sheep', 'Snake', 'Sparrow', 'Squirrel', 'Tiger', 'Truck', 'Turkey', 'Van', 'Wolf', 'Wombat', 'Woodpecker', 'X-Bow', 'Zebra']

```

---

## 🏋️ Model Training

To train the YOLOv8 model using CUDA acceleration, FP16 mixed precision, and automated weight deployment to `models/best.pt`:

```powershell
python src/train.py data/raw/data.yaml

```

**Key Training Hyperparameters:**

* **Base Model:** `yolov8n.pt`
* **Resolution:** 640x640
* **Batch Size:** 8 (Optimized for 4GB VRAM)
* **AMP:** Enabled (`True`)
* **Workers:** 2 (Prevents Windows multiprocessing freezes)

---

## 🔔 Discord Webhook Setup

1. Open your Discord Server → Navigate to the target channel → Click **Channel Settings (⚙️)**.
2. Go to **Integrations** → **Webhooks** → **New Webhook**.
3. Copy the **Webhook URL**.
4. Set it in `src/config.py` or provide it dynamically in the Streamlit UI under the **Predictor** tab:

```python
DISCORD_WEBHOOK_URL = "[https://discord.com/api/webhooks/YOUR_WEBHOOK_URL](https://discord.com/api/webhooks/YOUR_WEBHOOK_URL)"

```

---

## 🖥️ Running the Dashboard

Launch the multi-page surveillance dashboard:

```powershell
python -m streamlit run app.py

```

### Dashboard Overview:

* **🏠 Home Page:** System status, operational metrics, protected fauna showcase, and entry animations.
* **🎥 Live Predictor:** Supports Photo upload, Video upload, or live Webcam feed with real-time bounding boxes, confidence threshold slider, Discord trigger toggle, and recent snapshot gallery.
* **📈 Analytics & Graphs:** 24-hour diurnal activity vs threat spikes (Plotly), threat category breakdown donut chart, and weekly sector density heatmap.
* **📖 About Page:** Pipeline architectural breakdown, hardware utilization profiles, and runtime specifications.

---

## 📊 Evaluation & Verification

To evaluate detection performance and generate confusion matrices across the test split:

```powershell
# Run test predictions
python -c "from ultralytics import YOLO; model = YOLO('models/best.pt'); model.predict(source='data/raw/test/images', save=True, conf=0.35, device=0)"

# Compute class-wise mAP metrics
python -c "from ultralytics import YOLO; model = YOLO('models/best.pt'); model.val(data='data/raw/data.yaml', device=0)"

```

---

## 🛡️ Threat Tiers

| Tier | Classes | Action | Bounding Box Color |
| --- | --- | --- | --- |
| **Critical Threats** | `Hunter`, `Rifle`, `Pistol`, `Knife`, `X-Bow`, `Rope` | High-Priority Discord Alert + Local Snapshot Log | 🔴 Red |
| **Vehicle Threats** | `Jeep`, `Car`, `Truck`, `Van`, `Bike`, `Helicopter` | Discord Warning Embed + Database Entry | 🟠 Orange |
| **Monitored Wildlife** | `Elephant`, `Tiger`, `Lion`, `Zebra`, `Leopard`, etc. | Migration Path Logging / Normal Surveillance | 🟢 Green |

---

## 📜 License

Distributed under the **MIT License**. See `LICENSE` for more information.

```

```