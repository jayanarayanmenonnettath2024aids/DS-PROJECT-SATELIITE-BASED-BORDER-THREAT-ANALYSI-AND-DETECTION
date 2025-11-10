# src/detection/change_detection.py
# -*- coding: utf-8 -*-
import numpy as np
import rasterio
from rasterio.mask import mask
import geopandas as gpd
from shapely.geometry import box
from skimage.morphology import opening, closing, disk
import os
from rasterio.features import shapes
import json
import sys
import io

# Fix Windows console encoding for Unicode
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

def compute_ndvi(red, nir):
    """
    Compute Normalized Difference Vegetation Index.
    
    Args:
        red: Red band array
        nir: Near-infrared band array
    
    Returns:
        NDVI array with values in range [-1, 1]
    """
    red = red.astype('float32')
    nir = nir.astype('float32')
    ndvi = (nir - red) / (nir + red + 1e-6)
    return ndvi

def ndvi_change_mask(tif_before, tif_after, out_mask_path, threshold=0.2):
    """
    Detect changes in vegetation between two time periods using NDVI.
    
    Args:
        tif_before: Path to earlier time period GeoTIFF
        tif_after: Path to later time period GeoTIFF
        out_mask_path: Output path for change mask
        threshold: NDVI difference threshold for change detection
    
    Returns:
        Path to output mask
    """
    # Assumes both tifs have same shape and bands: [R,G,B,NIR]
    with rasterio.open(tif_before) as src1, rasterio.open(tif_after) as src2:
        red1 = src1.read(1)
        nir1 = src1.read(4)
        red2 = src2.read(1)
        nir2 = src2.read(4)
        ndvi1 = compute_ndvi(red1, nir1)
        ndvi2 = compute_ndvi(red2, nir2)
        diff = ndvi2 - ndvi1
        mask_arr = (diff < -threshold).astype('uint8')  # vegetation loss or clearing
        # morphological cleanup
        mask_arr = opening(mask_arr, disk(3))
        mask_arr = closing(mask_arr, disk(5))
        # Save mask
        meta = src1.meta.copy()
        meta.update(count=1, dtype='uint8')
        with rasterio.open(out_mask_path, 'w', **meta) as dst:
            dst.write(mask_arr, 1)
    print(f"[OK] Change mask saved to {out_mask_path}")
    return out_mask_path

def mask_to_polygons(mask_tif, output_geojson):
    """
    Convert a binary mask to polygon features.
    
    Args:
        mask_tif: Path to binary mask GeoTIFF
        output_geojson: Output path for GeoJSON
    
    Returns:
        Path to output GeoJSON
    """
    with rasterio.open(mask_tif) as src:
        mask = src.read(1)
        transform = src.transform
        results = (
            {"properties": {"raster_val": int(v)}, "geometry": s}
            for i, (s, v) in enumerate(
                shapes(mask, mask=(mask > 0), transform=transform)
            )
        )
        geoms = [r for r in results]
        if len(geoms) > 0:
            gdf = gpd.GeoDataFrame.from_features(geoms)
            gdf.crs = src.crs
            gdf.to_file(output_geojson, driver="GeoJSON")
            print(f"[OK] Found {len(gdf)} hotspot polygons, saved to {output_geojson}")
        else:
            print("[WARNING] No hotspots detected")
    return output_geojson

if __name__ == "__main__":
    before = "data/processed/date1_truecolor.tif"
    after = "data/processed/date2_truecolor.tif"
    maskpath = "data/processed/change_mask.tif"
    
    if os.path.exists(before) and os.path.exists(after):
        # Use lower threshold to detect more changes
        ndvi_change_mask(before, after, maskpath, threshold=0.1)
        mask_to_polygons(maskpath, "results/hotspots.geojson")
    else:
        print(f"[WARNING] Input files not found. Please prepare {before} and {after} first.")
