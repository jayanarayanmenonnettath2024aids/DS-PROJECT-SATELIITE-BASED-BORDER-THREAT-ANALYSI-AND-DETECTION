#!/usr/bin/env python3
"""
Download REAL Sentinel-2 satellite data using Copernicus DataSpace
Credentials already saved in .env file
"""

import os
from dotenv import load_dotenv
from sentinelhub import SHConfig, BBox, CRS, MimeType, SentinelHubRequest, DataCollection, bbox_to_dimensions
from pathlib import Path
import datetime

# Load credentials from .env
load_dotenv()

# Configure Sentinel Hub
config = SHConfig()
config.sh_client_id = os.getenv("SENTINEL_USER_ID")
config.sh_client_secret = os.getenv("SENTINEL_PASSWORD")
config.sh_base_url = 'https://sh.dataspace.copernicus.eu'
config.sh_token_url = 'https://identity.dataspace.copernicus.eu/auth/realms/CDSE/protocol/openid-connect/token'

def download_real_border_imagery(border_name, bbox_coords, output_dir="data/raw/sentinel/real"):
    """
    Download REAL Sentinel-2 imagery for Indian borders
    
    Args:
        border_name: Name of border (e.g., "Pakistan_LOC")
        bbox_coords: [min_lon, min_lat, max_lon, max_lat]
        output_dir: Where to save images
    """
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    print(f"📡 Downloading REAL Sentinel-2 data for {border_name}...")
    
    # Define area of interest
    bbox = BBox(bbox=bbox_coords, crs=CRS.WGS84)
    size = bbox_to_dimensions(bbox, resolution=10)  # 10m resolution
    
    # True color image request
    evalscript_true_color = """
    //VERSION=3
    function setup() {
        return {
            input: ["B02", "B03", "B04"],
            output: { bands: 3 }
        };
    }
    function evaluatePixel(sample) {
        return [2.5 * sample.B04, 2.5 * sample.B03, 2.5 * sample.B02];
    }
    """
    
    # Get data from last 30 days
    time_interval = (
        datetime.datetime.now() - datetime.timedelta(days=30),
        datetime.datetime.now()
    )
    
    request = SentinelHubRequest(
        evalscript=evalscript_true_color,
        input_data=[
            SentinelHubRequest.input_data(
                data_collection=DataCollection.SENTINEL2_L2A,
                time_interval=time_interval,
                maxcc=0.3,  # Max 30% cloud cover
            )
        ],
        responses=[
            SentinelHubRequest.output_response('default', MimeType.PNG)
        ],
        bbox=bbox,
        size=size,
        config=config
    )
    
    # Download
    image = request.get_data()[0]
    
    output_path = f"{output_dir}/{border_name}_sentinel2_real.png"
    
    from PIL import Image
    import numpy as np
    img = Image.fromarray(np.uint8(image * 255))
    img.save(output_path)
    
    print(f"✅ Downloaded REAL imagery to: {output_path}")
    return output_path

if __name__ == "__main__":
    print("=" * 60)
    print("🛰️  REAL SENTINEL-2 DATA DOWNLOADER")
    print("=" * 60)
    print()
    
    # Check credentials
    if not os.getenv("SENTINEL_USER_ID"):
        print("❌ Credentials not found in .env file!")
        print("Please check your .env file has:")
        print("  SENTINEL_USER_ID=...")
        print("  SENTINEL_PASSWORD=...")
        exit(1)
    
    print("✅ Credentials loaded from .env")
    print()
    
    # High-priority border areas (examples)
    borders = {
        "Kashmir_LOC": [74.5, 33.5, 75.5, 34.5],  # Kashmir Line of Control
        "Punjab_Border": [74.0, 30.5, 75.0, 31.5],  # Punjab-Pakistan border
        "Rajasthan_Border": [70.5, 25.0, 71.5, 26.0],  # Rajasthan desert border
    }
    
    print("📥 Downloading REAL satellite imagery for critical borders...")
    print()
    
    downloaded = []
    for border_name, coords in borders.items():
        try:
            path = download_real_border_imagery(border_name, coords)
            downloaded.append(path)
        except Exception as e:
            print(f"⚠️  Error downloading {border_name}: {e}")
            print("This might mean:")
            print("  1. No recent cloud-free imagery available")
            print("  2. Credentials need to be verified at dataspace.copernicus.eu")
            print("  3. API quota limits reached")
    
    print()
    print("=" * 60)
    print(f"✅ Downloaded {len(downloaded)} REAL satellite images!")
    print("=" * 60)
    print()
    
    if downloaded:
        print("📂 Files saved to:")
        for f in downloaded:
            print(f"  - {f}")
        print()
        print("🎯 Next: Process with change detection:")
        print("  python src/detection/change_detection.py")
    else:
        print("⚠️  No images downloaded. Please check:")
        print("  1. Credentials at: https://dataspace.copernicus.eu")
        print("  2. Internet connection")
        print("  3. API quotas")
