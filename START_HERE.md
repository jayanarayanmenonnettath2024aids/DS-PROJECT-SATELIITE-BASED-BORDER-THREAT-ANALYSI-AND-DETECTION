# 🎯 START HERE - COMPLETE SETUP GUIDE

## ✅ What You Get (NO API KEYS NEEDED!):

- ✅ Satellite imagery processing (FREE sample data)
- ✅ Change detection (NDVI analysis)
- ✅ Object detection (YOLO training)
- ✅ Risk prediction model
- ✅ Interactive dashboard
- ✅ All code working locally

---

## ⚡ FASTEST PATH (15 minutes):

### Step 1: Open PowerShell

```powershell
# Navigate to project
cd c:\Users\JAYAN\Downloads\ds\satellite-intrusion

# Check Python (need 3.8+)
python --version
```

### Step 2: Run Auto-Setup

**Option A: PowerShell Script (Recommended)**
```powershell
# Allow script execution (if needed)
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Run setup
.\setup.ps1
```

**Option B: Python Script**
```powershell
# Create venv manually first
python -m venv venv
.\venv\Scripts\Activate.ps1

# Run Python setup
python setup.py
```

**Option C: Manual (if scripts fail)**
```powershell
# Create & activate venv
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install packages
pip install --upgrade pip
pip install numpy pandas opencv-python matplotlib seaborn requests tqdm Pillow python-dotenv
pip install rasterio geopandas shapely fiona pyproj
pip install scikit-image scikit-learn xgboost
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
pip install ultralytics
pip install streamlit streamlit-folium folium
pip install jupyter notebook ipykernel

# Create directories
python -c "from src.utils import ensure_dirs; ensure_dirs()"
```

### Step 3: Get Sample Data (NO API KEYS!)

```powershell
# Download FREE satellite images
python src/data/download_sentinel.py
# When prompted, choose: 1 (FREE sample data)

# Download FREE training dataset
python src/data/download_sample_dataset.py
# When prompted, choose: 1 (Minimal test dataset)
```

### Step 4: Test Everything

```powershell
# Test 1: Verify imports
python -c "import numpy, cv2, rasterio, torch, ultralytics; print('✓ All working!')"

# Test 2: Process satellite data
python src/data/preprocess.py

# Test 3: Run change detection
python src/detection/change_detection.py

# Test 4: Launch dashboard
streamlit run src/dashboard/app.py
```

If `streamlit run` opens browser to http://localhost:8501 - **YOU'RE DONE!** 🎉

---

## 🔑 API KEYS (OPTIONAL - For Later):

### You DON'T need any API keys to start!

But if you want better data later:

### 1. **Copernicus (Sentinel-2 Data)** - FREE
- Register: https://dataspace.copernicus.eu/
- Time: 5 minutes
- Get: Username + Password
- Use: Real satellite imagery for your AOI

**Where to put:**
Create `.env` file in project root:
```
SENTINEL_USER=your_email@example.com
SENTINEL_PASSWORD=your_password
```

### 2. **Google Earth Engine** - FREE
- Register: https://earthengine.google.com/signup/
- Time: 1-2 days (needs approval)
- Get: Google account access
- Use: Cloud processing of satellite data

**Setup:**
```powershell
pip install earthengine-api
earthengine authenticate
```

### 3. **Hugging Face** - FREE
- Register: https://huggingface.co/join
- Time: 2 minutes
- Get: API token
- Use: Download pre-trained models & datasets

**Where to put:**
```
HF_TOKEN=hf_xxxxxxxxxxxxxxxxxxxxx
```

---

## 📋 WHAT EACH FILE DOES:

### Data Download & Processing:
- `src/data/download_sentinel.py` - Get satellite images (FREE samples or Copernicus API)
- `src/data/download_sample_dataset.py` - Get UAV training data (FREE)
- `src/data/preprocess.py` - Process images, create chips
- `src/data/tile_utils.py` - Tile large images into smaller chips

### Detection:
- `src/detection/change_detection.py` - Find changes in satellite images (NDVI)
- `src/detection/detector_trainer.py` - Train YOLO for object detection

### Risk Model:
- `src/risk/risk_model.py` - Predict intrusion risk using XGBoost

### Dashboard:
- `src/dashboard/app.py` - Streamlit web interface

### Utilities:
- `src/utils.py` - Helper functions
- `setup.py` - Auto-installer
- `setup.ps1` - PowerShell auto-installer

---

## 🚨 COMMON ERRORS & FIXES:

### Error: "pip install rasterio fails"
**Solution 1:** Use conda instead
```powershell
conda install -c conda-forge rasterio
```

**Solution 2:** Download precompiled wheel
- Go to: https://www.lfd.uci.edu/~gohlke/pythonlibs/#rasterio
- Download .whl for your Python version
- Install: `pip install path\to\file.whl`

### Error: "geopandas install fails"
**Solution:** Install dependencies first
```powershell
pip install wheel
pip install pyproj fiona shapely
pip install geopandas
```

### Error: "torch too big / slow download"
**Solution:** Use CPU version (smaller, faster)
```powershell
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

### Error: "Cannot run PowerShell scripts"
**Solution:** Enable script execution
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Error: "ModuleNotFoundError"
**Solution:** Make sure venv is activated
```powershell
# You should see (venv) in prompt
.\venv\Scripts\Activate.ps1

# Then install missing package
pip install <package_name>
```

### Error: "Streamlit won't start"
**Solution:** Check if port is already in use
```powershell
# Use different port
streamlit run src/dashboard/app.py --server.port 8502
```

---

## 📊 QUICK TEST COMMANDS:

### Check what's installed:
```powershell
pip list
```

### Test specific package:
```powershell
python -c "import torch; print(torch.__version__)"
python -c "import ultralytics; print('YOLO OK')"
python -c "import rasterio; print('Rasterio OK')"
```

### See project structure:
```powershell
tree /F /A
```

### Check downloaded data:
```powershell
dir data\raw\sentinel
dir data\datasets
```

---

## 🎯 WORKING PIPELINE (Once Setup Complete):

```powershell
# 1. Download data (FREE samples, no API keys)
python src/data/download_sentinel.py          # Satellite imagery
python src/data/download_sample_dataset.py    # Training dataset

# 2. Process satellite data
python src/data/preprocess.py                 # Create chips from images

# 3. Run change detection
python src/detection/change_detection.py      # Find vegetation changes

# 4. Train detector (optional, takes time)
python src/detection/detector_trainer.py      # Train YOLO model

# 5. Build risk model
python src/risk/risk_model.py                 # XGBoost risk scoring

# 6. View results
streamlit run src/dashboard/app.py            # Launch dashboard
```

---

## 📁 WHERE FILES ARE SAVED:

```
data/
├── raw/
│   └── sentinel/           ← Downloaded satellite images
├── processed/
│   ├── chips/             ← Tiled image chips
│   └── change_mask.tif    ← Change detection output
├── datasets/
│   └── minimal/           ← Training data
│       ├── images/
│       └── labels/
└── aois/
    └── sample_aoi.geojson ← Area of interest

models/
└── yolov8/
    └── exp/
        └── weights/
            └── best.pt    ← Trained model weights

results/
├── hotspots.geojson       ← Detected change areas
└── risk_grid.geojson      ← Risk predictions
```

---

## 💡 TIPS FOR SUCCESS:

1. **Start with minimal dataset** - Test pipeline before downloading large data
2. **Use CPU-only PyTorch** - Much faster to install, works fine for testing
3. **Skip API keys initially** - Use FREE sample data first
4. **Test each step** - Don't run everything at once
5. **Check file sizes** - If downloads seem stuck, check internet connection

---

## ⏱️ TIME ESTIMATES:

- Install Python packages: **10-15 min**
- Download sample data: **2-5 min**
- Process & test: **5 min**
- Train small model: **10-30 min** (CPU) or **2-5 min** (GPU)
- **TOTAL: ~30-60 minutes to full working system!**

---

## 🎓 LEARNING PATH:

### Day 1 (TODAY): Get it working
- ✅ Install all packages
- ✅ Download sample data
- ✅ Run each script
- ✅ See results in dashboard

### Day 2: Understand the code
- 📖 Read through source files
- 🔧 Modify parameters
- 📊 Experiment with different thresholds

### Day 3: Improve with real data
- 🌍 Register for Copernicus (free)
- 📥 Download real satellite data for your AOI
- 🎯 Train on better datasets

### Day 4: Customize & extend
- 🎨 Improve dashboard
- 🤖 Train better models
- 📈 Add more features

---

## 📞 NEED HELP?

Tell me:
1. Which step you're on
2. Exact error message
3. Your Python version: `python --version`
4. Your OS: Windows 10/11?

I'll fix it immediately!

---

## 🎉 SUCCESS CHECKLIST:

- [ ] Python 3.8+ installed
- [ ] Virtual environment created & activated
- [ ] All packages installed (`pip list` shows 50+ packages)
- [ ] Sample data downloaded
- [ ] Scripts run without errors
- [ ] Streamlit dashboard opens in browser
- [ ] Can see map in dashboard

If all checked - **YOU'RE READY TO GO!** 🚀

---

**Next file to read:** `SETUP_TODAY.md` (detailed step-by-step)
**API keys guide:** `API_KEYS_GUIDE.md` (optional, for later)
