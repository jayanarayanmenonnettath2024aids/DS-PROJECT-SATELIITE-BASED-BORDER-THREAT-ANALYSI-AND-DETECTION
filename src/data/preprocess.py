# src/data/preprocess.py
import rasterio
from rasterio.plot import reshape_as_image
import numpy as np
import os
from pathlib import Path
from rasterio.windows import Window
from tqdm import tqdm

def read_band_as_array(tif_path, band_index=1):
    """Read a single band from a GeoTIFF file."""
    with rasterio.open(tif_path) as src:
        return src.read(band_index)

def save_chip(arr, transform, crs, out_path):
    """
    Save a numpy array as a GeoTIFF chip.
    
    Args:
        arr: numpy array of shape (channels, h, w)
        transform: rasterio transform
        crs: coordinate reference system
        out_path: output file path
    """
    bands, h, w = arr.shape
    meta = {
        'driver': 'GTiff',
        'height': h,
        'width': w,
        'count': bands,
        'dtype': arr.dtype,
        'crs': crs,
        'transform': transform
    }
    with rasterio.open(out_path, 'w', **meta) as dst:
        dst.write(arr)

def create_chips(rgb_tif, out_dir, chip_size=512, stride=512):
    """
    Create smaller chips from a large GeoTIFF for training/inference.
    
    Args:
        rgb_tif: Input GeoTIFF path
        out_dir: Output directory for chips
        chip_size: Size of each chip in pixels
        stride: Stride for sliding window
    """
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    with rasterio.open(rgb_tif) as src:
        meta = src.meta.copy()
        chip_count = 0
        for i in tqdm(range(0, src.height, stride), desc="Creating chips"):
            for j in range(0, src.width, stride):
                h = min(chip_size, src.height - i)
                w = min(chip_size, src.width - j)
                window = Window(j, i, w, h)
                arr = src.read(window=window)  # shape (bands, h, w)
                if arr.shape[1] < 32 or arr.shape[2] < 32:
                    continue
                out_path = os.path.join(out_dir, f"chip_{i}_{j}.tif")
                transform = src.window_transform(window)
                save_chip(arr, transform, src.crs, out_path)
                chip_count += 1
        print(f"✓ Created {chip_count} chips in {out_dir}")

# COPILOT TODO: Complete the function `merge_sentinel_bands(input_safe_dir, out_tif)` that:
# - Locates band files (B04, B03, B02, B08) in the Sentinel .SAFE folder
# - Reads them with rasterio, resamples to common resolution if needed
# - Stacks them into a single GeoTIFF with order [R,G,B,NIR]
# - Applies a simple cloud mask using QA60 or by thresholding brightness to remove bright clouds
# - Saves output to out_tif and returns its path
# - Provide robust error handling and verbose logging.

def merge_sentinel_bands(input_safe_dir, out_tif):
    """
    TODO: Merge Sentinel-2 bands into a single multi-band GeoTIFF.
    
    This function should:
    1. Locate B04 (Red), B03 (Green), B02 (Blue), B08 (NIR) in .SAFE directory
    2. Resample all to common resolution (10m)
    3. Stack into single GeoTIFF [R, G, B, NIR]
    4. Apply cloud masking using QA60 or brightness threshold
    5. Save to out_tif
    
    Args:
        input_safe_dir: Path to Sentinel-2 .SAFE directory
        out_tif: Output path for merged GeoTIFF
    
    Returns:
        Path to output GeoTIFF
    """
    # TODO: Implement this function
    # COPILOT PROMPT: Complete this function following the requirements above
    pass

if __name__ == "__main__":
    # Example: combine Sentinel bands 4,3,2 into RGB tif beforehand
    input_tif = "data/processed/true_color.tif"
    if os.path.exists(input_tif):
        create_chips(input_tif, "data/processed/chips")
    else:
        print(f"Input file {input_tif} not found. Run merge_sentinel_bands first.")
