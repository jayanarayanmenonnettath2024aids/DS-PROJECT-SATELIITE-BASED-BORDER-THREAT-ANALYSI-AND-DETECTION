# src/detection/detector_trainer.py
# -*- coding: utf-8 -*-
"""
Train YOLOv8 (ultralytics) on UAV dataset converted to COCO format.
This is a starter script: Copilot will fill training hyperparams and dataset conversion utilities.
"""

from ultralytics import YOLO
import os
import json
from pathlib import Path
import sys
import io

# Fix Windows console encoding for Unicode
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

def train_detector(data_yaml="data/uav_coco.yaml", epochs=10, out_dir="models/yolov8"):
    """
    Train YOLOv8 object detector on UAV dataset.
    
    Args:
        data_yaml: Path to YOLO dataset configuration file
        epochs: Number of training epochs (reduced to 10 for faster demo)
        out_dir: Output directory for model weights
    
    Returns:
        Path to best model weights
    """
    # data_yaml should include train/val paths and class names
    model = YOLO("yolov8n.pt")  # start from a small pretrained model
    
    # Train model with appropriate hyperparameters
    model.train(
        data=data_yaml,
        epochs=epochs,
        imgsz=640,
        batch=8,
        workers=4,
        project=out_dir,
        name="exp",
        patience=5,  # Stop earlier if no improvement
        save=True,
        plots=True
    )
    
    # returns path to best weights
    best_weights = os.path.join(out_dir, "exp", "weights", "best.pt")
    print(f"[OK] Training complete! Best weights saved to {best_weights}")
    return best_weights

# COPILOT TODO: Implement functions `convert_visdrone_to_coco(visdrone_dir, out_coco_json)` 
# and enhance `train_yolov8(data_yaml, epochs, project_dir)`:
# - conversion should parse VisDrone annotation format (txt) and output COCO JSON
# - train function should call ultralytics.YOLO(...).train with sensible defaults (imgsz, batch, patience)
# - ensure the function saves best weights and prints mAP metrics
# - include comments on expected folder format

def convert_visdrone_to_coco(visdrone_dir, out_coco_json):
    """
    TODO: Convert VisDrone annotation format to COCO format.
    
    VisDrone format (per image):
    - annotations/image_name.txt
    - Each line: <bbox_left>,<bbox_top>,<bbox_width>,<bbox_height>,<score>,<object_category>,<truncation>,<occlusion>
    
    COCO format:
    - Single JSON with: images[], annotations[], categories[]
    
    Args:
        visdrone_dir: Directory containing VisDrone dataset
        out_coco_json: Output path for COCO JSON file
    
    Expected folder structure:
        visdrone_dir/
        ├─ images/
        │  ├─ train/
        │  └─ val/
        └─ annotations/
           ├─ train/
           └─ val/
    """
    # TODO: Implement this function
    # COPILOT PROMPT: Implement VisDrone to COCO conversion
    pass

def run_detector_inference(weights_path, image_path, conf_threshold=0.25):
    """
    Run inference on a single image using trained YOLO model.
    
    Args:
        weights_path: Path to trained model weights
        image_path: Path to input image
        conf_threshold: Confidence threshold for detections
    
    Returns:
        Detection results
    """
    model = YOLO(weights_path)
    results = model.predict(
        source=image_path,
        conf=conf_threshold,
        save=False,
        verbose=False
    )
    return results

if __name__ == "__main__":
    # Check if data yaml exists
    data_yaml = "data/uav_coco.yaml"
    if os.path.exists(data_yaml):
        train_detector(data_yaml)
    else:
        print(f"[WARNING] Data configuration not found: {data_yaml}")
        print("Please create dataset YAML file first or convert VisDrone dataset.")
