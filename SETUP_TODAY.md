# 🚀 GET WORKING CODE IN 15 MINUTES - NO API KEYS!

Follow these exact steps to get everything running TODAY.

---

## ⚡ STEP 1: Install Python Packages (5 mins)

Open PowerShell in the project folder and run:

```powershell
cd c:\Users\JAYAN\Downloads\ds\satellite-intrusion

# Create virtual environment
python -m venv venv

# Activate it
.\venv\Scripts\Activate.ps1

# If you get execution policy error, run this first:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Install core packages (essential ones first)
pip install --upgrade pip
pip install numpy pandas opencv-python matplotlib seaborn requests tqdm Pillow python-dotenv

# Install geospatial libraries
pip install rasterio geopandas shapely fiona pyproj

# Install ML libraries
pip install scikit-image scikit-learn xgboost

# Install PyTorch (choose ONE based on your system):
# For CPU only (smaller, faster install):
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu

# OR for NVIDIA GPU (if you have one):
# pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118

# Install YOLO
pip install ultralytics

# Install Streamlit
pip install streamlit streamlit-folium folium

# Install Jupyter
pip install jupyter notebook ipykernel

# Optional (only if you want Copernicus API later):
# pip install sentinelsat
```

---

## ⚡ STEP 2: Create Data Directories (1 min)

```powershell
# Still in PowerShell with venv activated:
python -c "from src.utils import ensure_dirs; ensure_dirs()"
```

---

## ⚡ STEP 3: Download FREE Sample Data (2 mins)

```powershell
# Download sample satellite imagery (NO API KEY NEEDED!)
python src/data/download_sentinel.py
# When prompted, choose option 1 (FREE sample data)
```

This downloads free Sentinel-2 sample images from Hugging Face.

---

## ⚡ STEP 4: Test the Code (2 mins each)

### Test 1: Check if imports work
```powershell
python -c "import numpy, cv2, rasterio, geopandas; print('✓ All imports working!')"
```

### Test 2: Test preprocessing
```powershell
python src/data/preprocess.py
```

### Test 3: Test change detection
```powershell
python src/detection/change_detection.py
```

### Test 4: Launch Dashboard
```powershell
streamlit run src/dashboard/app.py
```

This should open a browser at `http://localhost:8501`

---

## ⚡ STEP 5: Download UAV Dataset for Training (5 mins)

We'll use a FREE dataset from Hugging Face or Roboflow:

### Option A: Use Sample COCO Dataset (easiest)
```powershell
# I'll create a script to download sample dataset
python src/data/download_sample_dataset.py
```

### Option B: Use VisDrone Dataset (better quality)
```powershell
# Download from https://github.com/VisDrone/VisDrone-Dataset
# Or use the download script:
python src/data/download_visdrone.py
```

---

## 🎯 WHAT TO DO IF SOMETHING FAILS:

### Error: "pip install fails"
```powershell
# Install packages one by one to find which one fails
pip install numpy
pip install pandas
# ... etc
```

### Error: "torch installation too slow"
```powershell
# Use CPU version (much faster):
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

### Error: "rasterio install fails"
```powershell
# Download precompiled wheel:
# 1. Go to: https://www.lfd.uci.edu/~gohlke/pythonlibs/#rasterio
# 2. Download appropriate .whl file for your Python version
# 3. Install: pip install path\to\downloaded.whl
```

### Error: "geopandas install fails"
```powershell
# Install dependencies first:
pip install wheel
pip install GDAL
pip install Fiona
pip install geopandas
```

---

## 📊 VERIFY EVERYTHING WORKS:

Run this test script:

```powershell
python -c "
import sys
print('Python:', sys.version)

packages = [
    'numpy', 'pandas', 'cv2', 'matplotlib', 
    'rasterio', 'geopandas', 'sklearn',
    'torch', 'ultralytics', 'streamlit'
]

print('\nChecking packages:')
for pkg in packages:
    try:
        __import__(pkg)
        print(f'✓ {pkg}')
    except ImportError:
        print(f'✗ {pkg} - NOT INSTALLED')
"
```

---

## 🎉 YOU'RE READY!

If all tests pass, you can now:

1. ✅ Download satellite data (free samples)
2. ✅ Process and create chips
3. ✅ Run change detection
4. ✅ Train YOLO detector
5. ✅ View results in dashboard

---

## 🔧 TROUBLESHOOTING GUIDE:

### "ModuleNotFoundError: No module named 'X'"
```powershell
pip install X
```

### "DLL load failed" or "ImportError" with rasterio/geopandas
```powershell
# Install from conda instead:
conda install -c conda-forge rasterio geopandas
```

### Python version issues
```powershell
# Check version (need 3.8+):
python --version

# If too old, download Python 3.10 or 3.11 from python.org
```

---

## ⏱️ TIMELINE:

- [ ] Install packages: **10 mins**
- [ ] Download sample data: **2 mins**
- [ ] Test all scripts: **5 mins**
- [ ] Launch dashboard: **1 min**

**TOTAL: ~15-20 minutes to working demo!**

---

## 📞 NEED HELP?

If stuck, tell me:
1. Which step failed?
2. What's the exact error message?
3. Your Python version (`python --version`)
4. Your OS (Windows 10/11?)

I'll fix it immediately!
