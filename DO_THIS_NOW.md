# 🚀 DO THIS NOW - Step by Step

This is exactly what you need to do RIGHT NOW to get everything working.

---

## ⏱️ TIME NEEDED: 20 minutes

---

## STEP 1: Open PowerShell (1 min)

1. Press `Windows + X`
2. Click **"Windows PowerShell"** or **"Terminal"**
3. Navigate to project:

```powershell
cd c:\Users\JAYAN\Downloads\ds\satellite-intrusion
```

---

## STEP 2: Check Python (1 min)

```powershell
python --version
```

**You should see:** Python 3.8 or higher (e.g., Python 3.10.x)

**If you see an error:**
- Download Python from: https://www.python.org/downloads/
- Install Python 3.10 or 3.11
- Check "Add Python to PATH" during installation
- Restart PowerShell

---

## STEP 3: Install Everything (10 min)

### Option A: Automatic (Recommended)

```powershell
# Allow script execution
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Run auto-installer
.\setup.ps1
```

**What this does:**
- Creates virtual environment
- Installs all packages
- Creates directories
- Tests installation

**When prompted:**
- "Do you have NVIDIA GPU?" → Press `1` (for No/CPU)

### Option B: Manual (if setup.ps1 fails)

```powershell
# Create virtual environment
python -m venv venv

# Activate it
.\venv\Scripts\Activate.ps1

# Upgrade pip
python -m pip install --upgrade pip

# Install packages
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

---

## STEP 4: Test Installation (2 min)

```powershell
# Run test script
python test_system.py
```

**You should see:**
```
🎉 ALL TESTS PASSED! SYSTEM READY!
```

**If you see errors:**
- Note which package failed
- Install it manually: `pip install <package_name>`
- Run test again

---

## STEP 5: Download Sample Data (3 min)

### Get Satellite Images (NO API KEY!)

```powershell
python src/data/download_sentinel.py
```

**When prompted:**
```
Enter choice (1 or 2, default=1): 
```
→ Press `ENTER` (or type `1`)

**You should see:**
```
✅ Downloaded 2 sample files to data/raw/sentinel/
```

### Get Training Dataset (NO API KEY!)

```powershell
python src/data/download_sample_dataset.py
```

**When prompted:**
```
Enter choice (1-4, default=1):
```
→ Press `ENTER` (or type `1`)

**You should see:**
```
✓ Created test dataset with 10 train + 5 val images
✓ Created YAML config: data/uav_coco.yaml
```

---

## STEP 6: Launch Dashboard (1 min)

```powershell
streamlit run src/dashboard/app.py
```

**You should see:**
```
You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

**Your browser should automatically open to:**
`http://localhost:8501`

**You should see:**
- Dashboard with title "SurakshaNetra — Satellite Intrusion Prototype"
- Sidebar with controls
- Map view

---

## ✅ SUCCESS CHECKLIST

- [ ] PowerShell opened
- [ ] Navigated to project folder
- [ ] Python version checked (3.8+)
- [ ] Virtual environment created
- [ ] All packages installed
- [ ] Test script passed
- [ ] Sample satellite data downloaded
- [ ] Training dataset created
- [ ] Dashboard launches
- [ ] Browser shows dashboard

**If ALL checked → YOU'RE DONE!** 🎉

---

## 🚨 TROUBLESHOOTING

### "Set-ExecutionPolicy not working"

**Try:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy Unrestricted -Scope CurrentUser
```

Or use manual installation (Option B)

### "pip install fails"

**Common fixes:**

For `rasterio`:
```powershell
pip install rasterio --find-links=https://www.lfd.uci.edu/~gohlke/pythonlibs/
```

For `geopandas`:
```powershell
pip install wheel
pip install GDAL Fiona shapely pyproj
pip install geopandas
```

For `torch` (too slow):
```powershell
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

### "Virtual environment won't activate"

**Try:**
```powershell
.\venv\Scripts\Activate
```

Or:
```powershell
& ".\venv\Scripts\Activate.ps1"
```

### "test_system.py fails on package X"

**Fix:**
```powershell
pip install X
python test_system.py  # Run again
```

### "streamlit not found"

**Make sure venv is activated:**
```powershell
# You should see (venv) in prompt
.\venv\Scripts\Activate.ps1

# Then try again
streamlit run src/dashboard/app.py
```

### "Browser doesn't open"

**Manually open:**
1. Open browser
2. Go to: `http://localhost:8501`

---

## 📊 WHAT TO DO AFTER DASHBOARD WORKS

### Test the Pipeline:

```powershell
# Process satellite images
python src/data/preprocess.py

# Run change detection
python src/detection/change_detection.py

# Check results
dir results
```

### Explore the Code:

```powershell
# Open in editor
code .  # If you have VS Code

# Or open files individually
```

---

## 🎯 NEXT STEPS (AFTER TODAY)

### Day 2: Understand the Code
- Read `src/detection/change_detection.py`
- Read `src/detection/detector_trainer.py`
- Modify parameters and experiment

### Day 3: Get Real Data
- Register for Copernicus (5 min) → See `API_KEYS_COMPLETE_GUIDE.md`
- Download real satellite data for your area
- Process it through pipeline

### Day 4: Train Better Models
- Get real UAV datasets (VisDrone, DOTA)
- Train YOLO detector with more epochs
- Evaluate results

### Week 2: Customize & Present
- Improve dashboard
- Add features
- Prepare presentation
- Write report

---

## 📞 STUCK? TELL ME:

Copy and send me this:

```
STEP: [which step number?]
COMMAND: [what command did you run?]
ERROR: [paste full error message]
PYTHON VERSION: [output of: python --version]
OS: [Windows 10 or 11?]
```

I'll fix it immediately!

---

## 💡 QUICK COMMANDS REFERENCE

```powershell
# Activate venv
.\venv\Scripts\Activate.ps1

# Test system
python test_system.py

# Download data
python src/data/download_sentinel.py
python src/data/download_sample_dataset.py

# Process & detect
python src/data/preprocess.py
python src/detection/change_detection.py

# Launch dashboard
streamlit run src/dashboard/app.py

# Train detector
python src/detection/detector_trainer.py

# Deactivate venv (when done)
deactivate
```

---

## ⏱️ TIMELINE

```
[00:00] Open PowerShell, navigate to project
[00:01] Check Python version
[00:02] Start setup.ps1
[00:12] Setup complete, test system
[00:14] Download sample data
[00:17] Launch dashboard
[00:18] Browser opens, see dashboard
[00:20] ✅ SUCCESS!
```

---

## 🎉 WHEN YOU SEE THIS, YOU'VE WON:

```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
```

**And browser shows a map with controls.**

---

# 🚀 START NOW!

```powershell
cd c:\Users\JAYAN\Downloads\ds\satellite-intrusion
.\setup.ps1
```

**GO!** 💪

Tell me when you're done or if you hit any error!
