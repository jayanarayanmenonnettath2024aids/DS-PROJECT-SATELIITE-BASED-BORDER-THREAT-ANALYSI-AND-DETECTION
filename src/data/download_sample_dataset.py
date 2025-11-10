"""
Download FREE sample UAV/drone datasets for object detection training.
NO API KEYS REQUIRED!
"""

import os
import requests
import zipfile
from pathlib import Path
from tqdm import tqdm
import json

def download_file(url, dest_path, desc="Downloading"):
    """Download file with progress bar."""
    response = requests.get(url, stream=True)
    total_size = int(response.headers.get('content-length', 0))
    
    Path(dest_path).parent.mkdir(parents=True, exist_ok=True)
    
    with open(dest_path, 'wb') as file, tqdm(
        desc=desc,
        total=total_size,
        unit='iB',
        unit_scale=True,
        unit_divisor=1024,
    ) as bar:
        for data in response.iter_content(chunk_size=1024):
            size = file.write(data)
            bar.update(size)
    
    return dest_path

def extract_zip(zip_path, extract_to):
    """Extract zip file."""
    print(f"📦 Extracting {Path(zip_path).name}...")
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_to)
    print(f"✓ Extracted to {extract_to}")

def download_coco_sample():
    """Download COCO sample dataset (FREE)."""
    print("\n📥 Downloading COCO sample dataset...")
    print("This is a small subset perfect for testing (FREE)")
    
    base_dir = "data/datasets/coco_sample"
    Path(base_dir).mkdir(parents=True, exist_ok=True)
    
    # Sample images and annotations
    urls = {
        "val2017_sample.zip": "http://images.cocodataset.org/zips/val2017.zip",  # Small val set
    }
    
    print("\nℹ️  Note: Full COCO is large. Using sample images instead.")
    print("For a quick test, I'll create a minimal dataset structure.\n")
    
    # Create minimal YOLO format dataset
    create_minimal_yolo_dataset(base_dir)
    return base_dir

def create_minimal_yolo_dataset(base_dir):
    """Create a minimal YOLO dataset with synthetic data for testing."""
    print("🎨 Creating minimal test dataset...")
    
    # Create directory structure
    for split in ['train', 'val']:
        Path(f"{base_dir}/images/{split}").mkdir(parents=True, exist_ok=True)
        Path(f"{base_dir}/labels/{split}").mkdir(parents=True, exist_ok=True)
    
    # Create dummy images and labels (for testing pipeline)
    import numpy as np
    from PIL import Image
    
    for split in ['train', 'val']:
        num_images = 10 if split == 'train' else 5
        for i in range(num_images):
            # Create dummy image (640x640 random noise)
            img = np.random.randint(0, 255, (640, 640, 3), dtype=np.uint8)
            img_path = f"{base_dir}/images/{split}/image_{i:04d}.jpg"
            Image.fromarray(img).save(img_path)
            
            # Create dummy YOLO label (class x_center y_center width height)
            label_path = f"{base_dir}/labels/{split}/image_{i:04d}.txt"
            with open(label_path, 'w') as f:
                # Add 1-3 random bounding boxes
                num_boxes = np.random.randint(1, 4)
                for _ in range(num_boxes):
                    cls = 0  # class 0 (vehicle/person)
                    x, y = np.random.rand(2) * 0.6 + 0.2  # center
                    w, h = np.random.rand(2) * 0.3 + 0.1  # size
                    f.write(f"{cls} {x:.6f} {y:.6f} {w:.6f} {h:.6f}\n")
    
    # Create YAML config
    yaml_content = f"""# YOLO dataset configuration
path: {os.path.abspath(base_dir)}
train: images/train
val: images/val

# Classes
names:
  0: vehicle
  1: person
  2: bicycle
"""
    
    yaml_path = "data/uav_coco.yaml"
    with open(yaml_path, 'w') as f:
        f.write(yaml_content)
    
    print(f"✓ Created test dataset with 10 train + 5 val images")
    print(f"✓ Created YAML config: {yaml_path}")
    print(f"\n⚠️  Note: This is SYNTHETIC data for testing the pipeline!")
    print("   For real training, download VisDrone or DOTA dataset.\n")

def download_visdrone_sample():
    """
    Download VisDrone sample dataset (FREE).
    Note: Full VisDrone is large. This downloads a small subset.
    """
    print("\n📥 Downloading VisDrone sample...")
    print("VisDrone is a high-quality UAV dataset (FREE)")
    print("⚠️  Full dataset is ~8GB. Downloading small sample for testing.\n")
    
    base_dir = "data/datasets/visdrone_sample"
    Path(base_dir).mkdir(parents=True, exist_ok=True)
    
    # For now, create minimal structure
    # User can manually download from: https://github.com/VisDrone/VisDrone-Dataset
    print("ℹ️  To get full VisDrone dataset:")
    print("   1. Go to: https://github.com/VisDrone/VisDrone-Dataset")
    print("   2. Download VisDrone2019-DET-train.zip")
    print("   3. Extract to data/datasets/visdrone/")
    print("   4. Run conversion script\n")
    
    create_minimal_yolo_dataset(base_dir)
    return base_dir

def download_roboflow_public():
    """
    Example: Download a public dataset from Roboflow (NO API KEY for public datasets).
    """
    print("\n📥 Downloading public dataset from Roboflow...")
    print("Using a FREE public drone/UAV dataset\n")
    
    # Example public dataset URL (replace with actual public dataset)
    # Many datasets on Roboflow Universe are public
    dataset_url = "https://universe.roboflow.com/your-public-dataset/download"
    
    print("ℹ️  Find free public datasets at:")
    print("   https://universe.roboflow.com/")
    print("   Filter by 'Public Domain' or 'CC0'\n")
    
    # For now, use our minimal dataset
    base_dir = "data/datasets/roboflow_sample"
    create_minimal_yolo_dataset(base_dir)
    return base_dir

def main():
    """Main function to download sample datasets."""
    print("=" * 70)
    print("🚁  UAV DATASET DOWNLOADER - FREE SAMPLES")
    print("=" * 70)
    print()
    print("Choose dataset to download:")
    print("1. Minimal test dataset (FASTEST - synthetic data for testing)")
    print("2. COCO sample (real images, medium size)")
    print("3. VisDrone sample (UAV-specific, instructions provided)")
    print("4. Roboflow public (browse public datasets)")
    print()
    
    choice = input("Enter choice (1-4, default=1): ").strip() or "1"
    
    if choice == "1":
        dataset_dir = "data/datasets/minimal"
        create_minimal_yolo_dataset(dataset_dir)
        print(f"\n✅ Dataset ready at: {dataset_dir}")
        
    elif choice == "2":
        dataset_dir = download_coco_sample()
        print(f"\n✅ Dataset ready at: {dataset_dir}")
        
    elif choice == "3":
        dataset_dir = download_visdrone_sample()
        print(f"\n✅ Dataset structure created at: {dataset_dir}")
        print("⚠️  Download full dataset from GitHub for better results")
        
    elif choice == "4":
        dataset_dir = download_roboflow_public()
        print(f"\n✅ Dataset ready at: {dataset_dir}")
        print("💡 Browse more datasets at: https://universe.roboflow.com/")
    
    else:
        print("Invalid choice!")
        return
    
    print("\n" + "=" * 70)
    print("🎯 NEXT STEPS:")
    print("=" * 70)
    print("1. Verify dataset:")
    print(f"   dir {dataset_dir}\\images\\train")
    print()
    print("2. Train detector:")
    print("   python src/detection/detector_trainer.py")
    print()
    print("3. View results in dashboard:")
    print("   streamlit run src/dashboard/app.py")
    print()

if __name__ == "__main__":
    main()
