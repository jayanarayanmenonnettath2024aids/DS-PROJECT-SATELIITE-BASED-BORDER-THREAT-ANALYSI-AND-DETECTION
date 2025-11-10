# -*- coding: utf-8 -*-
"""
Create sample processed satellite imagery for testing change detection.
This generates synthetic multispectral images that can be used by change_detection.py
"""

import numpy as np
import rasterio
from rasterio.transform import from_bounds
import os
from pathlib import Path

def create_sample_satellite_image(output_path, width=512, height=512, seed=None):
    """
    Create a synthetic 4-band satellite image (R, G, B, NIR).
    
    Args:
        output_path: Path to save the GeoTIFF
        width: Image width in pixels
        height: Image height in pixels
        seed: Random seed for reproducibility
    """
    if seed is not None:
        np.random.seed(seed)
    
    # Create synthetic bands with realistic values
    # Red band (630-690 nm) - range 0-255
    red = np.random.randint(20, 180, (height, width), dtype=np.uint8)
    
    # Green band (520-600 nm) - range 0-255
    green = np.random.randint(30, 190, (height, width), dtype=np.uint8)
    
    # Blue band (450-520 nm) - range 0-255
    blue = np.random.randint(25, 170, (height, width), dtype=np.uint8)
    
    # NIR band (760-900 nm) - higher values for vegetation
    nir = np.random.randint(100, 250, (height, width), dtype=np.uint8)
    
    # Add some realistic features
    # Create vegetation areas (high NIR, moderate red/green)
    veg_mask = np.random.rand(height, width) > 0.7
    nir[veg_mask] = np.random.randint(180, 250, np.sum(veg_mask))
    red[veg_mask] = np.random.randint(20, 80, np.sum(veg_mask))
    green[veg_mask] = np.random.randint(50, 120, np.sum(veg_mask))
    
    # Create water bodies (low NIR, low red, moderate blue)
    water_mask = np.random.rand(height, width) > 0.85
    nir[water_mask] = np.random.randint(0, 30, np.sum(water_mask))
    red[water_mask] = np.random.randint(10, 50, np.sum(water_mask))
    green[water_mask] = np.random.randint(20, 70, np.sum(water_mask))
    blue[water_mask] = np.random.randint(40, 120, np.sum(water_mask))
    
    # Create bare soil/urban areas
    urban_mask = np.random.rand(height, width) > 0.9
    nir[urban_mask] = np.random.randint(80, 150, np.sum(urban_mask))
    red[urban_mask] = np.random.randint(120, 200, np.sum(urban_mask))
    green[urban_mask] = np.random.randint(110, 190, np.sum(urban_mask))
    blue[urban_mask] = np.random.randint(100, 180, np.sum(urban_mask))
    
    # Define geographic bounds (example: somewhere in India)
    # These are fake coordinates for demonstration
    bounds = (74.0, 26.0, 76.0, 28.0)  # (west, south, east, north)
    transform = from_bounds(*bounds, width, height)
    
    # Create output directory if it doesn't exist
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Write the GeoTIFF
    with rasterio.open(
        output_path,
        'w',
        driver='GTiff',
        height=height,
        width=width,
        count=4,  # 4 bands: R, G, B, NIR
        dtype=np.uint8,
        crs='EPSG:4326',
        transform=transform,
    ) as dst:
        dst.write(red, 1)
        dst.write(green, 2)
        dst.write(blue, 3)
        dst.write(nir, 4)
        
        # Set band descriptions
        dst.set_band_description(1, 'Red')
        dst.set_band_description(2, 'Green')
        dst.set_band_description(3, 'Blue')
        dst.set_band_description(4, 'NIR')
    
    print(f"[OK] Created sample image: {output_path}")
    return output_path

def create_changed_image(base_image_path, output_path, change_percentage=0.15):
    """
    Create a second image with simulated changes from the base image.
    
    Args:
        base_image_path: Path to the base GeoTIFF
        output_path: Path to save the changed GeoTIFF
        change_percentage: Percentage of pixels to modify (0.0 to 1.0)
    """
    with rasterio.open(base_image_path) as src:
        # Read all bands
        red = src.read(1).astype(np.float32)
        green = src.read(2).astype(np.float32)
        blue = src.read(3).astype(np.float32)
        nir = src.read(4).astype(np.float32)
        
        height, width = red.shape
        
        # Create larger contiguous change areas (not random pixels)
        num_change_regions = int(20 * change_percentage)
        
        red_changed = red.copy()
        green_changed = green.copy()
        nir_changed = nir.copy()
        
        for _ in range(num_change_regions):
            # Random center for change region
            cx = np.random.randint(50, width - 50)
            cy = np.random.randint(50, height - 50)
            
            # Random size (10-40 pixels radius)
            radius = np.random.randint(10, 40)
            
            # Create circular change region
            y_grid, x_grid = np.ogrid[:height, :width]
            mask = ((x_grid - cx)**2 + (y_grid - cy)**2) <= radius**2
            
            # Simulate vegetation loss - dramatic NDVI decrease
            # Reduce NIR significantly (vegetation reflects high NIR)
            nir_changed[mask] = np.clip(nir[mask] * 0.2, 0, 255)
            
            # Increase red (bare soil/construction reflects more red)
            red_changed[mask] = np.clip(red[mask] * 2.0, 100, 255)
            
            # Moderate increase in green
            green_changed[mask] = np.clip(green[mask] * 1.3, 0, 255)
        
        # Convert back to uint8
        red_changed = red_changed.astype(np.uint8)
        green_changed = green_changed.astype(np.uint8)
        nir_changed = nir_changed.astype(np.uint8)
        
        # Write the modified image
        meta = src.meta.copy()
        with rasterio.open(output_path, 'w', **meta) as dst:
            dst.write(red_changed, 1)
            dst.write(green_changed, 2)
            dst.write(blue.astype(np.uint8), 3)
            dst.write(nir_changed, 4)
            
            dst.set_band_description(1, 'Red')
            dst.set_band_description(2, 'Green')
            dst.set_band_description(3, 'Blue')
            dst.set_band_description(4, 'NIR')
    
    print(f"[OK] Created changed image with {num_change_regions} change regions: {output_path}")
    return output_path

if __name__ == "__main__":
    # Create output directory
    processed_dir = Path("data/processed")
    processed_dir.mkdir(parents=True, exist_ok=True)
    
    print("Creating sample processed satellite images...")
    print("-" * 60)
    
    # Create first time period image
    date1_path = processed_dir / "date1_truecolor.tif"
    create_sample_satellite_image(str(date1_path), width=512, height=512, seed=42)
    
    # Create second time period image with changes
    date2_path = processed_dir / "date2_truecolor.tif"
    create_changed_image(str(date1_path), str(date2_path), change_percentage=0.20)
    
    print("-" * 60)
    print("[OK] Sample processed images created successfully!")
    print(f"     - {date1_path}")
    print(f"     - {date2_path}")
    print()
    print("You can now run change detection:")
    print("  python src/detection/change_detection.py")
    print("Or use the dashboard button: 🔍 RUN CHANGE DETECTION")
