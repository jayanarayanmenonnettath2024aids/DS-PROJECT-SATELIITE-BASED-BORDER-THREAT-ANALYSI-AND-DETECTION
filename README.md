# 🛰️ Satellite Data-Based Border Intrusion Detection & Threat Prediction System

**Phase-1 prototype (student project)**: End-to-end pipeline demonstrating change detection, UAV-based detection simulation, and risk scoring with a Streamlit dashboard.

## 🎯 Project Overview

This system combines:
- **Satellite imagery analysis** (Sentinel-2) for change detection
- **Object detection** (YOLOv8) on UAV imagery
- **Risk prediction** using XGBoost on spatial features
- **Interactive dashboard** for visualization

## 📁 Repository Structure

```
satellite-intrusion/
├─ data/                          # (gitignored) raw & processed data
│  ├─ raw/                        # Raw Sentinel-2 downloads
│  ├─ processed/                  # Preprocessed chips and tiles
│  └─ aois/                       # Area of interest GeoJSON files
├─ notebooks/
│  └─ 01_explore_sentinel.ipynb   # Exploratory analysis
├─ src/
│  ├─ data/
│  │  ├─ download_sentinel.py     # Sentinel-2 data download
│  │  ├─ preprocess.py            # Band merging, chipping
│  │  └─ tile_utils.py            # Tile utilities
│  ├─ detection/
│  │  ├─ change_detection.py      # NDVI-based change detection
│  │  └─ detector_trainer.py      # YOLO training & inference
│  ├─ risk/
│  │  └─ risk_model.py            # XGBoost risk scoring
│  ├─ dashboard/
│  │  └─ app.py                   # Streamlit dashboard
│  └─ utils.py                    # Common utilities
├─ models/                         # (gitignored) trained weights
├─ results/                        # Output GeoJSONs and masks
├─ requirements.txt
├─ README.md
└─ .gitignore
```

## 🚀 Quick Start

### 1. Environment Setup

Create a Python virtual environment and install dependencies:

```powershell
# Create virtual environment
python -m venv venv

# Activate (Windows PowerShell)
.\venv\Scripts\Activate.ps1

# Install requirements
pip install -r requirements.txt
```

### 2. Prepare Directories

```powershell
python -c "from src.utils import ensure_dirs; ensure_dirs()"
```

### 3. Download Satellite Data

**Option A: Using sentinelsat** (requires Copernicus account)

Set environment variables:
```powershell
$env:SENTINEL_USER = "your_username"
$env:SENTINEL_PASSWORD = "your_password"
```

Create an AOI GeoJSON file in `data/aois/my_aoi.geojson`, then:

```powershell
python src/data/download_sentinel.py
```

**Option B: Manual download**
- Visit [Copernicus Open Access Hub](https://scihub.copernicus.eu/)
- Download Sentinel-2 Level-2A tiles for your area
- Place in `data/raw/sentinel/`

**Option C: Google Earth Engine** (advanced)
- Export tiles using GEE Python API

### 4. Preprocess Data

Merge Sentinel bands and create chips:

```powershell
# First, merge bands (TODO: complete merge_sentinel_bands function)
# Then create chips
python src/data/preprocess.py
```

### 5. Run Change Detection

```powershell
python src/detection/change_detection.py
```

This generates:
- `data/processed/change_mask.tif` - Binary change mask
- `results/hotspots.geojson` - Polygon features of detected changes

### 6. Train Object Detector (Optional)

Download UAV dataset (e.g., VisDrone) and convert to COCO format:

```powershell
python src/detection/detector_trainer.py
```

### 7. Build Risk Model

```powershell
python src/risk/risk_model.py
```

Outputs:
- `results/risk_grid.geojson` - Grid with risk scores
- `models/risk_model.pkl` - Trained XGBoost model

### 8. Launch Dashboard

```powershell
streamlit run src/dashboard/app.py
```

Open browser to `http://localhost:8501`

## 📊 Copilot Integration - TODO Prompts

The following functions have TODO stubs for GitHub Copilot to complete:

### A) Complete preprocessing cloud-masking & band merging

**File**: `src/data/preprocess.py`

**Prompt**:
```
COPILOT: Complete the function `merge_sentinel_bands(input_safe_dir, out_tif)` that:
- Locates band files (B04, B03, B02, B08) in the Sentinel .SAFE folder
- Reads them with rasterio, resamples to common resolution if needed
- Stacks them into a single GeoTIFF with order [R,G,B,NIR]
- Applies a simple cloud mask using QA60 or by thresholding brightness to remove bright clouds
- Saves output to out_tif and returns its path
- Provide robust error handling and verbose logging.
```

### B) Make detector_trainer.py dataset conversion + training

**File**: `src/detection/detector_trainer.py`

**Prompt**:
```
COPILOT: Implement functions `convert_visdrone_to_coco(visdrone_dir, out_coco_json)` and enhance training:
- conversion should parse VisDrone annotation format (txt) and output COCO JSON
- train function should call ultralytics.YOLO(...).train with sensible defaults (imgsz, batch, patience)
- ensure the function saves best weights and prints mAP metrics
- include comments on expected folder format
```

### C) Finish risk_model feature join from CSV detections

**File**: `src/risk/risk_model.py`

**Prompt**:
```
COPILOT: Implement `build_grid_features(...)` missing pieces:
- read detections CSV (columns: lat, lon, timestamp, class)
- project detections to EPSG:3857 and spatially join counts to each grid cell
- compute distance to nearest road if roads_geojson is provided
- return final GeoDataFrame with features and save to results/risk_grid.geojson
```

### D) Improve Streamlit app with layer toggles, AOI loader, and sample inference button

**File**: `src/dashboard/app.py`

**Prompt**:
```
COPILOT: Enhance Streamlit app:
- Add file upload widgets for hotspots GeoJSON, risk GeoJSON and detector output CSV
- Add toggles for show_hotspots, show_risk, show_detections
- Implement an "Run Inference on New Chip" button that:
    - loads a chip image (uploaded)
    - runs a provided inference function `run_detector_on_chip(chip_path, weights_path)`
    - overlays detections on the map popup
- Add side panel with simple model metrics (if exists)
```

### E) Add unit tests & GitHub Action

**Prompt**:
```
COPILOT: Create basic pytest tests for:
- `compute_ndvi()` producing expected range [-1,1]
- `ndvi_change_mask()` returns file and mask non-empty
And add a simple GitHub Actions yaml to run tests on push.
```

## 🧪 Testing

Run tests (after creating test files):

```powershell
pytest tests/
```

## 📚 Datasets

### Sentinel-2
- **Source**: [Copernicus Open Access Hub](https://scihub.copernicus.eu/)
- **Type**: Multispectral satellite imagery (10-60m resolution)
- **Usage**: Change detection via NDVI analysis

### UAV Datasets (for object detection)
- **VisDrone**: [VisDrone Dataset](http://aiskyeye.com/)
- **DOTA**: [DOTA Dataset](https://captain-whu.github.io/DOTA/)
- **Usage**: Training YOLOv8 for vehicle/person detection

## ⚙️ Technologies

- **Geospatial**: `rasterio`, `geopandas`, `shapely`
- **Image Processing**: `opencv-python`, `scikit-image`, `numpy`
- **ML/DL**: `torch`, `ultralytics`, `scikit-learn`, `xgboost`
- **Visualization**: `streamlit`, `folium`, `matplotlib`
- **API** (optional): `fastapi`, `uvicorn`

## 🔒 Safety & Academic Integrity Notes

**Important for submission:**

1. ✅ Uses **public satellite imagery** and UAV datasets for training
2. ⚠️ **Limitations acknowledged**:
   - Resolution constraints (10m Sentinel-2)
   - Temporal lag in satellite revisit times
   - Lack of ground-truth validation for border events
3. 📝 **Proof-of-concept only** - not operational accuracy
4. 🎓 **Student project** - educational purposes

## 📝 License

This is a student research project. Use responsibly and ethically.

## 🤝 Contributing

This is a prototype project. Contributions welcome via pull requests.

## 📧 Contact

For questions about this project, please open an issue.

---

**SurakshaNetra v1.0** | *Protecting borders through intelligent surveillance*
