import os
import sys
import shutil
import torch
from ultralytics import YOLO

def verify_cuda_environment():
    """Validates GPU availability and cleans CUDA cache before training starts."""
    if not torch.cuda.is_available():
        raise RuntimeError("CUDA is not available. Please verify PyTorch CUDA installation.")
    
    gpu_name = torch.cuda.get_device_name(0)
    total_mem = torch.cuda.get_device_properties(0).total_memory / (1024 ** 3)
    print("=" * 60)
    print(f"🚀 Training Device: {gpu_name}")
    print(f"🧠 Total VRAM: {total_mem:.2f} GB")
    print(f"⚡ PyTorch Version: {torch.__version__}")
    print("=" * 60)
    
    torch.cuda.empty_cache()
    return 0

def run_training(
    data_yaml_path: str,
    epochs: int = 50,
    batch_size: int = 8,
    imgsz: int = 640
):
    """Executes YOLOv8 fine-tuning pipeline tailored for 4GB VRAM."""
    device_id = verify_cuda_environment()
    
    if not os.path.exists(data_yaml_path):
        raise FileNotFoundError(f"Data configuration file not found at: {data_yaml_path}")
    
    model = YOLO("yolov8n.pt")
    
    print(f"\n[INFO] Starting training with data config: {data_yaml_path}")
    print(f"[INFO] Settings: Epochs={epochs}, Batch={batch_size}, ImageSize={imgsz}, Device={device_id}\n")
    
    results = model.train(
        data=data_yaml_path,
        epochs=epochs,
        imgsz=imgsz,
        batch=batch_size,
        device=device_id,
        amp=True,
        workers=2,
        cache=False,
        optimizer="auto",
        close_mosaic=10,
        patience=15,
        save=True,
        save_period=5,
        project="runs/detect",
        name="wildlife_v8_gpu",
        exist_ok=True
    )
    
    # Dynamic path retrieval directly from YOLO training results
    save_dir = results.save_dir
    best_weight_source = os.path.join(save_dir, "weights", "best.pt")
    target_weight_dest = os.path.join("models", "best.pt")
    
    if os.path.exists(best_weight_source):
        os.makedirs("models", exist_ok=True)
        shutil.copy(best_weight_source, target_weight_dest)
        print("\n" + "=" * 60)
        print("✅ Training completed successfully!")
        print(f"📦 Best model exported to: {target_weight_dest}")
        print("=" * 60)
    else:
        print(f"⚠️ Weights not found at {best_weight_source}")

if __name__ == "__main__":
    torch.multiprocessing.freeze_support()
    data_path = sys.argv[1] if len(sys.argv) > 1 else "data/raw/data.yaml"
    run_training(data_yaml_path=data_path, epochs=50, batch_size=8, imgsz=640)