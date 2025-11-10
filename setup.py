"""
Simple setup script - alternative to PowerShell script.
Run this AFTER creating virtual environment and activating it.
"""

import subprocess
import sys
import os

def run_command(cmd, description):
    """Run a shell command and report status."""
    print(f"\n{'='*60}")
    print(f"  {description}")
    print(f"{'='*60}")
    try:
        subprocess.check_call(cmd, shell=True)
        print(f"✓ {description} - SUCCESS")
        return True
    except subprocess.CalledProcessError:
        print(f"✗ {description} - FAILED")
        return False

def main():
    print("""
    ╔═══════════════════════════════════════════════════════════╗
    ║  SATELLITE INTRUSION DETECTION - AUTO INSTALLER          ║
    ╚═══════════════════════════════════════════════════════════╝
    """)
    
    # Check Python version
    print(f"Python version: {sys.version}")
    if sys.version_info < (3, 8):
        print("❌ ERROR: Python 3.8+ required!")
        sys.exit(1)
    
    print("\n📦 This will install all required packages.")
    print("⏱️  Estimated time: 10-15 minutes\n")
    
    input("Press ENTER to start installation...")
    
    # Upgrade pip
    run_command(
        f"{sys.executable} -m pip install --upgrade pip",
        "Upgrading pip"
    )
    
    # Install core packages
    core_packages = [
        "numpy", "pandas", "opencv-python", "matplotlib", "seaborn",
        "requests", "tqdm", "Pillow", "python-dotenv"
    ]
    
    for pkg in core_packages:
        run_command(
            f"{sys.executable} -m pip install {pkg}",
            f"Installing {pkg}"
        )
    
    # Install geospatial packages
    print("\n🌍 Installing geospatial packages (may take longer)...")
    geo_packages = ["rasterio", "geopandas", "shapely", "fiona", "pyproj"]
    
    for pkg in geo_packages:
        success = run_command(
            f"{sys.executable} -m pip install {pkg}",
            f"Installing {pkg}"
        )
        if not success:
            print(f"⚠️  {pkg} failed. You may need to install via conda:")
            print(f"   conda install -c conda-forge {pkg}")
    
    # Install ML packages
    print("\n🤖 Installing ML packages...")
    run_command(
        f"{sys.executable} -m pip install scikit-image scikit-learn xgboost",
        "Installing scikit packages"
    )
    
    # PyTorch
    print("\n🔥 Installing PyTorch...")
    print("Choose version:")
    print("1. CPU only (faster download, smaller)")
    print("2. GPU (NVIDIA CUDA)")
    choice = input("Choice (1 or 2, default=1): ").strip() or "1"
    
    if choice == "2":
        torch_url = "https://download.pytorch.org/whl/cu118"
    else:
        torch_url = "https://download.pytorch.org/whl/cpu"
    
    run_command(
        f"{sys.executable} -m pip install torch torchvision --index-url {torch_url}",
        "Installing PyTorch"
    )
    
    # YOLO
    run_command(
        f"{sys.executable} -m pip install ultralytics",
        "Installing Ultralytics YOLO"
    )
    
    # Dashboard
    print("\n📊 Installing dashboard packages...")
    run_command(
        f"{sys.executable} -m pip install streamlit streamlit-folium folium",
        "Installing Streamlit"
    )
    
    # Jupyter
    run_command(
        f"{sys.executable} -m pip install jupyter notebook ipykernel",
        "Installing Jupyter"
    )
    
    # Create directories
    print("\n📁 Creating project directories...")
    from src.utils import ensure_dirs
    ensure_dirs()
    print("✓ Directories created")
    
    # Test imports
    print("\n" + "="*60)
    print("  TESTING INSTALLATION")
    print("="*60)
    
    packages_to_test = {
        'numpy': 'NumPy',
        'pandas': 'Pandas',
        'cv2': 'OpenCV',
        'matplotlib': 'Matplotlib',
        'rasterio': 'Rasterio',
        'geopandas': 'GeoPandas',
        'sklearn': 'Scikit-learn',
        'torch': 'PyTorch',
        'ultralytics': 'Ultralytics YOLO',
        'streamlit': 'Streamlit'
    }
    
    success_count = 0
    failed_count = 0
    
    for module, name in packages_to_test.items():
        try:
            __import__(module)
            print(f"  ✓ {name}")
            success_count += 1
        except ImportError:
            print(f"  ✗ {name} - FAILED")
            failed_count += 1
    
    print(f"\n📊 Result: {success_count} OK, {failed_count} failed")
    
    if failed_count == 0:
        print("\n" + "="*60)
        print("  🎉 INSTALLATION SUCCESSFUL!")
        print("="*60)
        print("\n🚀 NEXT STEPS:")
        print("\n1. Download sample satellite data:")
        print("   python src/data/download_sentinel.py")
        print("\n2. Download training dataset:")
        print("   python src/data/download_sample_dataset.py")
        print("\n3. Launch dashboard:")
        print("   streamlit run src/dashboard/app.py")
        print("\n📚 See SETUP_TODAY.md for detailed guide")
    else:
        print("\n⚠️  Some packages failed to install.")
        print("See error messages above.")
        print("\n💡 Try installing failed packages individually:")
        print("   pip install <package_name>")
        print("\nOr use conda:")
        print("   conda install -c conda-forge <package_name>")

if __name__ == "__main__":
    main()
