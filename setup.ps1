# MASTER SETUP SCRIPT - Run this to install everything
# Saves this as: setup.ps1

Write-Host "============================================" -ForegroundColor Cyan
Write-Host "  SATELLITE INTRUSION DETECTION - SETUP" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# Check Python
Write-Host "[1/8] Checking Python..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Python not found!" -ForegroundColor Red
    Write-Host "Please install Python 3.8+ from python.org" -ForegroundColor Red
    exit 1
}
Write-Host "Found: $pythonVersion" -ForegroundColor Green

# Create virtual environment
Write-Host ""
Write-Host "[2/8] Creating virtual environment..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "Virtual environment already exists" -ForegroundColor Green
} else {
    python -m venv venv
    Write-Host "Virtual environment created" -ForegroundColor Green
}

# Activate virtual environment
Write-Host ""
Write-Host "[3/8] Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1
if ($LASTEXITCODE -ne 0) {
    Write-Host "If you see execution policy error, run:" -ForegroundColor Yellow
    Write-Host "Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser" -ForegroundColor Yellow
    exit 1
}
Write-Host "Activated!" -ForegroundColor Green

# Upgrade pip
Write-Host ""
Write-Host "[4/8] Upgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip | Out-Null
Write-Host "Pip upgraded" -ForegroundColor Green

# Install core packages
Write-Host ""
Write-Host "[5/8] Installing core packages..." -ForegroundColor Yellow
Write-Host "This may take 5-10 minutes..." -ForegroundColor Cyan

$corePackages = @(
    "numpy",
    "pandas",
    "opencv-python",
    "matplotlib",
    "seaborn",
    "requests",
    "tqdm",
    "Pillow",
    "python-dotenv"
)

foreach ($pkg in $corePackages) {
    Write-Host "  Installing $pkg..." -NoNewline
    pip install $pkg --quiet
    if ($LASTEXITCODE -eq 0) {
        Write-Host " OK" -ForegroundColor Green
    } else {
        Write-Host " FAILED" -ForegroundColor Red
    }
}

# Install geospatial packages
Write-Host ""
Write-Host "[6/8] Installing geospatial packages..." -ForegroundColor Yellow
Write-Host "These may take longer..." -ForegroundColor Cyan

$geoPackages = @(
    "rasterio",
    "geopandas",
    "shapely",
    "fiona",
    "pyproj"
)

foreach ($pkg in $geoPackages) {
    Write-Host "  Installing $pkg..." -NoNewline
    pip install $pkg --quiet
    if ($LASTEXITCODE -eq 0) {
        Write-Host " OK" -ForegroundColor Green
    } else {
        Write-Host " FAILED (may need conda)" -ForegroundColor Yellow
    }
}

# Install ML packages
Write-Host ""
Write-Host "[7/8] Installing ML packages..." -ForegroundColor Yellow
Write-Host "This will take the longest (PyTorch is large)..." -ForegroundColor Cyan

pip install scikit-image scikit-learn xgboost --quiet
Write-Host "  Installed scikit packages" -ForegroundColor Green

# Ask about PyTorch version
Write-Host ""
Write-Host "Do you have an NVIDIA GPU?" -ForegroundColor Yellow
Write-Host "1. No, CPU only (faster install, smaller size)"
Write-Host "2. Yes, I have NVIDIA GPU (slower install, larger size)"
$gpuChoice = Read-Host "Choice (1 or 2, default=1)"

if ($gpuChoice -eq "2") {
    Write-Host "  Installing PyTorch with CUDA support..." -ForegroundColor Cyan
    pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
} else {
    Write-Host "  Installing PyTorch CPU version..." -ForegroundColor Cyan
    pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
}

Write-Host "  Installing Ultralytics YOLO..." -ForegroundColor Cyan
pip install ultralytics --quiet

# Install dashboard packages
Write-Host ""
Write-Host "[8/8] Installing dashboard packages..." -ForegroundColor Yellow
pip install streamlit streamlit-folium folium jupyter notebook ipykernel --quiet
Write-Host "  Installed Streamlit & Jupyter" -ForegroundColor Green

# Create directories
Write-Host ""
Write-Host "Creating project directories..." -ForegroundColor Yellow
python -c "from src.utils import ensure_dirs; ensure_dirs()"
Write-Host "Directories created" -ForegroundColor Green

# Test installation
Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "  TESTING INSTALLATION" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan

$testScript = @"
import sys
print('Python:', sys.version.split()[0])
print('\nTesting packages:')

packages = {
    'numpy': 'NumPy',
    'pandas': 'Pandas',
    'cv2': 'OpenCV',
    'matplotlib': 'Matplotlib',
    'rasterio': 'Rasterio',
    'geopandas': 'GeoPandas',
    'sklearn': 'Scikit-learn',
    'torch': 'PyTorch',
    'ultralytics': 'YOLO',
    'streamlit': 'Streamlit'
}

success = 0
failed = 0

for pkg, name in packages.items():
    try:
        __import__(pkg)
        print(f'  ✓ {name}')
        success += 1
    except ImportError as e:
        print(f'  ✗ {name} - FAILED')
        failed += 1

print(f'\nResult: {success} OK, {failed} failed')
if failed == 0:
    print('\n🎉 ALL PACKAGES INSTALLED SUCCESSFULLY!')
else:
    print(f'\n⚠️  {failed} packages failed to install')
"@

python -c $testScript

# Final message
Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "  SETUP COMPLETE!" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "NEXT STEPS:" -ForegroundColor Green
Write-Host "1. Download sample data:" -ForegroundColor White
Write-Host "   python src/data/download_sentinel.py" -ForegroundColor Cyan
Write-Host ""
Write-Host "2. Download training dataset:" -ForegroundColor White
Write-Host "   python src/data/download_sample_dataset.py" -ForegroundColor Cyan
Write-Host ""
Write-Host "3. Launch dashboard:" -ForegroundColor White
Write-Host "   streamlit run src/dashboard/app.py" -ForegroundColor Cyan
Write-Host ""
Write-Host "For detailed instructions, see: SETUP_TODAY.md" -ForegroundColor Yellow
Write-Host ""
