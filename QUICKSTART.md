# 🚀 Quick Start Guide - SurakshaNetra

## One-Command Setup (Windows PowerShell)

### Step 1: Create Environment
```powershell
# Navigate to project
cd satellite-intrusion

# Create virtual environment
python -m venv venv

# Activate environment
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Initialize Directories
```powershell
python -c "from src.utils import ensure_dirs; ensure_dirs()"
```

## Quick Test Run (Without Real Data)

### Test 1: Generate Sample Data & Run Change Detection
```powershell
# This will create dummy data and test the pipeline
python -c "
import numpy as np
import rasterio
from pathlib import Path

# Create dummy before/after images
Path('data/processed').mkdir(parents=True, exist_ok=True)
meta = {
    'driver': 'GTiff',
    'height': 512,
    'width': 512,
    'count': 4,
    'dtype': 'uint16',
    'crs': 'EPSG:32643',
    'transform': rasterio.transform.from_bounds(0, 0, 5120, 5120, 512, 512)
}

# Before image (healthy vegetation)
with rasterio.open('data/processed/date1_truecolor.tif', 'w', **meta) as dst:
    dst.write(np.random.randint(1000, 3000, (512, 512), dtype='uint16'), 1)  # R
    dst.write(np.random.randint(1500, 3500, (512, 512), dtype='uint16'), 2)  # G
    dst.write(np.random.randint(1000, 2500, (512, 512), dtype='uint16'), 3)  # B
    dst.write(np.random.randint(4000, 6000, (512, 512), dtype='uint16'), 4)  # NIR

# After image (with clearing)
with rasterio.open('data/processed/date2_truecolor.tif', 'w', **meta) as dst:
    r = np.random.randint(1000, 3000, (512, 512), dtype='uint16')
    g = np.random.randint(1500, 3500, (512, 512), dtype='uint16')
    b = np.random.randint(1000, 2500, (512, 512), dtype='uint16')
    nir = np.random.randint(4000, 6000, (512, 512), dtype='uint16')
    # Simulate clearing in a patch
    r[200:300, 200:300] = np.random.randint(2000, 3000, (100, 100), dtype='uint16')
    nir[200:300, 200:300] = np.random.randint(2000, 3000, (100, 100), dtype='uint16')
    dst.write(r, 1)
    dst.write(g, 2)
    dst.write(b, 3)
    dst.write(nir, 4)

print('✓ Sample data created')
"

# Run change detection
python src/detection/change_detection.py
```

### Test 2: Generate Risk Grid
```powershell
python src/risk/risk_model.py
```

### Test 3: Launch Dashboard
```powershell
streamlit run src/dashboard/app.py
```

## Working with Real Data

### Option 1: Copernicus Hub (Requires Account)

1. **Create account**: https://scihub.copernicus.eu/dhus/#/self-registration

2. **Set credentials**:
```powershell
$env:SENTINEL_USER = "your_username"
$env:SENTINEL_PASSWORD = "your_password"
```

3. **Download data**:
```powershell
# Edit the AOI file first: data/aois/sample_aoi.geojson
python src/data/download_sentinel.py
```

### Option 2: Google Earth Engine (Advanced)

```python
# Install Earth Engine
pip install earthengine-api

# Authenticate
earthengine authenticate

# Use GEE export scripts (create custom script)
```

### Option 3: Manual Download

1. Visit https://scihub.copernicus.eu/dhus/
2. Search for Sentinel-2 L2A products
3. Download `.SAFE` folders
4. Place in `data/raw/sentinel/`

## Development Workflow

### 1. Data Pipeline
```powershell
# Preprocess Sentinel data
python src/data/preprocess.py

# Create chips for training
# (Chips will be created automatically by preprocess.py)
```

### 2. Change Detection
```powershell
python src/detection/change_detection.py
# Output: results/hotspots.geojson
```

### 3. Object Detection (Optional - Requires GPU)

```powershell
# Download VisDrone dataset first
# Then convert and train:
python src/detection/detector_trainer.py
```

### 4. Risk Modeling
```powershell
python src/risk/risk_model.py
# Output: results/risk_grid.geojson, models/risk_model.pkl
```

### 5. Visualization
```powershell
streamlit run src/dashboard/app.py
# Opens at http://localhost:8501
```

## Troubleshooting

### Import Errors
```powershell
# Make sure you're in the virtual environment
.\venv\Scripts\Activate.ps1

# Reinstall if needed
pip install -r requirements.txt --upgrade
```

### GDAL/Rasterio Issues on Windows
```powershell
# Use conda instead (easier for Windows)
conda create -n surakshaneta python=3.10
conda activate surakshaneta
conda install -c conda-forge rasterio geopandas
pip install -r requirements.txt
```

### PyTorch GPU Support
```powershell
# For NVIDIA GPU
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

### Streamlit Not Opening
```powershell
# Manually specify port
streamlit run src/dashboard/app.py --server.port 8502
```

## Next Steps with Copilot

Open the files with TODO comments and use the prompts from README.md:

1. **src/data/preprocess.py** - Complete `merge_sentinel_bands()`
2. **src/detection/detector_trainer.py** - Implement `convert_visdrone_to_coco()`
3. **src/risk/risk_model.py** - Complete detection CSV integration
4. **src/dashboard/app.py** - Add upload widgets and inference

## Useful Commands

```powershell
# View project structure
tree /F

# Check Python packages
pip list

# Run exploratory notebook
jupyter notebook notebooks/01_explore_sentinel.ipynb

# Check for errors
python -m py_compile src/**/*.py
```

## Resources

- 📚 [Rasterio Docs](https://rasterio.readthedocs.io/)
- 🗺️ [GeoPandas Guide](https://geopandas.org/en/stable/docs/user_guide.html)
- 🤖 [YOLOv8 Docs](https://docs.ultralytics.com/)
- 📊 [Streamlit Docs](https://docs.streamlit.io/)

---

**Need Help?** Open an issue in the repository or consult the full README.md
