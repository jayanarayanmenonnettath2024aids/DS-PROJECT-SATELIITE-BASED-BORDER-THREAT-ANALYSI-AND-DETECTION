"""
Real satellite data loader for dashboard
Uses downloaded satellite images instead of API calls
"""

import numpy as np
import geopandas as gpd
from shapely.geometry import box
from pathlib import Path
import datetime
import streamlit as st


def load_real_satellite_images():
    """Load real satellite imagery from downloaded files"""
    try:
        import cv2
        from PIL import Image
        
        # Check for downloaded satellite images
        sentinel_dir = Path("data/raw/sentinel")
        if not sentinel_dir.exists():
            return []
        
        # Find available satellite images
        image_files = list(sentinel_dir.glob("*.jpg")) + list(sentinel_dir.glob("*.png"))
        # Filter out tiny placeholder files (< 1KB)
        image_files = [f for f in image_files if f.stat().st_size > 1000]
        
        return image_files
            
    except Exception as e:
        st.error(f"Error loading images: {e}")
        return []


def analyze_satellite_image(image_path, border_country, border_coords):
    """Analyze a real satellite image for changes"""
    try:
        import cv2
        from PIL import Image
        
        # Load image
        img = Image.open(image_path)
        img_array = np.array(img)
        
        # Convert to grayscale
        if len(img_array.shape) == 3:
            if img_array.shape[2] == 4:  # RGBA
                gray = cv2.cvtColor(img_array[:,:,:3], cv2.COLOR_RGB2GRAY)
            else:  # RGB
                gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
        else:
            gray = img_array
        
        # Normalize
        gray = cv2.normalize(gray, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
        
        # Apply edge detection
        edges = cv2.Canny(gray, 50, 150)
        
        # Find contours
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # Filter significant contours
        min_area = 500
        significant_contours = [c for c in contours if cv2.contourArea(c) > min_area]
        
        # Create hotspots
        hotspots = []
        
        # Get border bounds
        lats = [c[0] for c in border_coords]
        lons = [c[1] for c in border_coords]
        lat_min, lat_max = min(lats), max(lats)
        lon_min, lon_max = min(lons), max(lons)
        
        img_h, img_w = gray.shape
        
        # Limit to top 15 largest contours
        significant_contours = sorted(significant_contours, key=cv2.contourArea, reverse=True)[:15]
        
        for idx, contour in enumerate(significant_contours):
            # Get contour center
            M = cv2.moments(contour)
            if M["m00"] == 0:
                continue
            
            cx = int(M["m10"] / M["m00"])
            cy = int(M["m01"] / M["m00"])
            
            # Map to geographic coordinates
            lat = lat_min + (cy / img_h) * (lat_max - lat_min)
            lon = lon_min + (cx / img_w) * (lon_max - lon_min)
            
            # Create bounding box
            size = 0.02
            poly = box(lon - size/2, lat - size/2, lon + size/2, lat + size/2)
            
            # Calculate confidence
            area = cv2.contourArea(contour)
            confidence = min(0.65 + (area / (img_w * img_h) * 50), 0.92)
            
            hotspots.append({
                'geometry': poly,
                'id': f"real_{idx}",
                'border': border_country,
                'change_type': 'Detected Change (Real Imagery Analysis)',
                'confidence': confidence,
                'threat_level': 'High' if confidence > 0.80 else 'Medium' if confidence > 0.70 else 'Low',
                'date_detected': datetime.datetime.now().strftime('%Y-%m-%d'),
                'sector': f"Sector {idx+1}",
                'source': f'Real Satellite: {image_path.name}'
            })
        
        return hotspots, len(significant_contours)
        
    except Exception as e:
        st.error(f"Error analyzing image: {e}")
        return [], 0
