# src/data/download_sentinel.py
"""
Download Sentinel-2 satellite imagery - Works with FREE sample data OR Copernicus API
NO API KEY REQUIRED to start! Uses free sample data by default.
"""

import os
import requests
from pathlib import Path
from tqdm import tqdm
import zipfile

# Optional: Load from .env file if exists
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# Copernicus credentials (optional - only needed for custom AOI downloads)
USER = os.environ.get("SENTINEL_USER_ID", None)
PASSWORD = os.environ.get("SENTINEL_PASSWORD", None)
API_URL = "https://catalogue.dataspace.copernicus.eu/odata/v1"

# FREE sample Sentinel-2 data (no auth required)
SAMPLE_DATA_URLS = {
    "sentinel_sample_1": "https://huggingface.co/datasets/satellogic/sample-sentinel2/resolve/main/sample_1.tif",
    "sentinel_sample_2": "https://huggingface.co/datasets/satellogic/sample-sentinel2/resolve/main/sample_2.tif",
}

def download_file(url, dest_path):
    """Download file with progress bar."""
    response = requests.get(url, stream=True)
    total_size = int(response.headers.get('content-length', 0))
    
    Path(dest_path).parent.mkdir(parents=True, exist_ok=True)
    
    with open(dest_path, 'wb') as file, tqdm(
        desc=Path(dest_path).name,
        total=total_size,
        unit='iB',
        unit_scale=True,
        unit_divisor=1024,
    ) as bar:
        for data in response.iter_content(chunk_size=1024):
            size = file.write(data)
            bar.update(size)
    
    return dest_path

def download_sample_data(out_dir="data/raw/sentinel"):
    """
    Download FREE sample Sentinel-2 data (NO API KEY REQUIRED!)
    Perfect for testing and development.
    """
    print("🌍 Downloading FREE Sentinel-2 sample data...")
    print("✓ No API keys required!")
    
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    downloaded_files = []
    
    for name, url in SAMPLE_DATA_URLS.items():
        dest_path = os.path.join(out_dir, f"{name}.tif")
        if os.path.exists(dest_path):
            print(f"✓ Already exists: {name}")
            downloaded_files.append(dest_path)
        else:
            try:
                print(f"📥 Downloading {name}...")
                download_file(url, dest_path)
                downloaded_files.append(dest_path)
                print(f"✓ Downloaded: {name}")
            except Exception as e:
                print(f"⚠ Failed to download {name}: {e}")
    
    print(f"\n✅ Downloaded {len(downloaded_files)} sample files to {out_dir}")
    return downloaded_files

def download_sentinel_with_api(aoi_geojson_path, date_from, date_to, out_dir="data/raw/sentinel"):
    """
    Download Sentinel-2 tiles using Copernicus API (REQUIRES API KEY).
    Only use this if you have registered at dataspace.copernicus.eu
    
    Args:
        aoi_geojson_path: Path to GeoJSON file defining area of interest
        date_from: Start date (YYYY-MM-DD string)
        date_to: End date (YYYY-MM-DD string)
        out_dir: Output directory for downloaded data
    """
    if not USER or not PASSWORD or USER == "your_username":
        print("❌ Copernicus credentials not found!")
        print("📚 See API_KEYS_GUIDE.md for how to get them (FREE)")
        print("💡 Or use download_sample_data() to work without API keys")
        return []
    
    try:
        from sentinelsat import SentinelAPI, read_geojson, geojson_to_wkt
    except ImportError:
        print("❌ sentinelsat not installed. Run: pip install sentinelsat")
        return []
    
    print(f"🌍 Connecting to Copernicus Data Space...")
    api = SentinelAPI(USER, PASSWORD, API_URL)
    footprint = geojson_to_wkt(read_geojson(aoi_geojson_path))
    
    print(f"🔍 Searching for products from {date_from} to {date_to}...")
    products = api.query(footprint,
                         date=(date_from, date_to),
                         platformname='Sentinel-2',
                         processinglevel='Level-2A',
                         cloudcoverpercentage=(0, 20))
    
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    print(f"✓ Found {len(products)} products")
    
    downloaded = []
    for prod_id, prod_info in products.items():
        title = prod_info['title']
        out_path = os.path.join(out_dir, f"{title}.zip")
        if os.path.exists(out_path):
            print(f"✓ Already downloaded: {title}")
            downloaded.append(out_path)
        else:
            print(f"📥 Downloading: {title}")
            try:
                api.download(prod_id, directory_path=out_dir)
                downloaded.append(out_path)
            except Exception as e:
                print(f"⚠ Failed: {e}")
    
    return downloaded

if __name__ == "__main__":
    print("=" * 60)
    print("🛰️  SENTINEL-2 DATA DOWNLOADER")
    print("=" * 60)
    print()
    print("Choose an option:")
    print("1. Download FREE sample data (NO API KEY NEEDED) - RECOMMENDED")
    print("2. Download custom AOI data (REQUIRES Copernicus account)")
    print()
    
    choice = input("Enter choice (1 or 2, default=1): ").strip() or "1"
    
    if choice == "1":
        print("\n📥 Downloading FREE sample data...")
        files = download_sample_data()
        print(f"\n✅ Done! Downloaded {len(files)} files")
        print("📂 Files saved to: data/raw/sentinel/")
        print("\n🎯 Next step: python src/data/preprocess.py")
    else:
        print("\n🔑 Using Copernicus API...")
        if not USER or USER == "your_username":
            print("\n❌ Please set your credentials first!")
            print("See API_KEYS_GUIDE.md for instructions")
        else:
            aoi = "data/aois/sample_aoi.geojson"
            if not os.path.exists(aoi):
                print(f"⚠ AOI file not found: {aoi}")
                print("Using sample AOI...")
            download_sentinel_with_api(aoi, "2024-08-01", "2024-09-30")
