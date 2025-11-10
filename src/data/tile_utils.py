# src/data/tile_utils.py
"""
Utility functions for working with satellite tiles and coordinate systems.
"""

import rasterio
from rasterio.warp import calculate_default_transform, reproject, Resampling
import numpy as np

def reproject_to_epsg(src_path, dst_path, dst_crs='EPSG:3857'):
    """
    Reproject a raster to a different CRS.
    
    Args:
        src_path: Source raster path
        dst_path: Destination raster path
        dst_crs: Target CRS (default: Web Mercator)
    """
    with rasterio.open(src_path) as src:
        transform, width, height = calculate_default_transform(
            src.crs, dst_crs, src.width, src.height, *src.bounds)
        kwargs = src.meta.copy()
        kwargs.update({
            'crs': dst_crs,
            'transform': transform,
            'width': width,
            'height': height
        })

        with rasterio.open(dst_path, 'w', **kwargs) as dst:
            for i in range(1, src.count + 1):
                reproject(
                    source=rasterio.band(src, i),
                    destination=rasterio.band(dst, i),
                    src_transform=src.transform,
                    src_crs=src.crs,
                    dst_transform=transform,
                    dst_crs=dst_crs,
                    resampling=Resampling.nearest)

def get_tile_bounds(tile_path):
    """Get the geographic bounds of a tile."""
    with rasterio.open(tile_path) as src:
        return src.bounds

def normalize_band(band_array, percentile_clip=2):
    """
    Normalize a band to 0-255 range with percentile clipping.
    
    Args:
        band_array: Input band array
        percentile_clip: Percentile to clip at both ends
    
    Returns:
        Normalized uint8 array
    """
    p_low = np.percentile(band_array, percentile_clip)
    p_high = np.percentile(band_array, 100 - percentile_clip)
    normalized = np.clip((band_array - p_low) / (p_high - p_low) * 255, 0, 255)
    return normalized.astype(np.uint8)
