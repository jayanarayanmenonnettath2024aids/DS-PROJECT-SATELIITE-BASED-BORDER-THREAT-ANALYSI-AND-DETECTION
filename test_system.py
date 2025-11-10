"""
Test script to verify all components are working correctly.
Run this after installation to ensure everything is set up properly.
"""

import sys
import os
from pathlib import Path

def print_header(text):
    """Print a formatted header."""
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70)

def test_imports():
    """Test if all required packages can be imported."""
    print_header("TESTING PACKAGE IMPORTS")
    
    packages = {
        'numpy': 'NumPy',
        'pandas': 'Pandas',
        'cv2': 'OpenCV',
        'matplotlib': 'Matplotlib',
        'rasterio': 'Rasterio (geospatial)',
        'geopandas': 'GeoPandas',
        'shapely': 'Shapely',
        'sklearn': 'Scikit-learn',
        'xgboost': 'XGBoost',
        'torch': 'PyTorch',
        'ultralytics': 'Ultralytics YOLO',
        'streamlit': 'Streamlit',
        'folium': 'Folium',
        'requests': 'Requests',
        'tqdm': 'TQDM',
        'PIL': 'Pillow'
    }
    
    success = 0
    failed = []
    
    for module, name in packages.items():
        try:
            __import__(module)
            print(f"  ✓ {name:30s} - OK")
            success += 1
        except ImportError as e:
            print(f"  ✗ {name:30s} - FAILED")
            failed.append((name, str(e)))
    
    print(f"\n📊 Result: {success}/{len(packages)} packages OK")
    
    if failed:
        print("\n⚠️  Failed packages:")
        for name, error in failed:
            print(f"    - {name}")
        return False
    else:
        print("🎉 All packages installed correctly!")
        return True

def test_directories():
    """Test if required directories exist."""
    print_header("TESTING DIRECTORY STRUCTURE")
    
    required_dirs = [
        "data/raw",
        "data/processed",
        "data/aois",
        "results",
        "models",
        "src/data",
        "src/detection",
        "src/risk",
        "src/dashboard"
    ]
    
    all_exist = True
    for dir_path in required_dirs:
        if os.path.exists(dir_path):
            print(f"  ✓ {dir_path}")
        else:
            print(f"  ✗ {dir_path} - MISSING")
            all_exist = False
    
    if all_exist:
        print("\n✓ All required directories exist")
    else:
        print("\n⚠️  Some directories missing. Run:")
        print("    python -c \"from src.utils import ensure_dirs; ensure_dirs()\"")
    
    return all_exist

def test_sample_data():
    """Test if sample data exists."""
    print_header("TESTING SAMPLE DATA")
    
    data_files = {
        "Sentinel sample data": "data/raw/sentinel",
        "AOI GeoJSON": "data/aois/sample_aoi.geojson",
        "COCO YAML": "data/uav_coco.yaml"
    }
    
    has_data = False
    for name, path in data_files.items():
        if os.path.exists(path):
            if os.path.isdir(path):
                files = list(Path(path).glob("*"))
                if files:
                    print(f"  ✓ {name}: {len(files)} files")
                    has_data = True
                else:
                    print(f"  ⚠ {name}: Directory empty")
            else:
                print(f"  ✓ {name}: Exists")
                has_data = True
        else:
            print(f"  ⚠ {name}: Not found")
    
    if not has_data:
        print("\n💡 Download sample data:")
        print("    python src/data/download_sentinel.py")
        print("    python src/data/download_sample_dataset.py")
    else:
        print("\n✓ Sample data available")
    
    return has_data

def test_python_version():
    """Test Python version."""
    print_header("CHECKING PYTHON VERSION")
    
    version = sys.version_info
    print(f"  Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major >= 3 and version.minor >= 8:
        print("  ✓ Python version is compatible (3.8+)")
        return True
    else:
        print("  ✗ Python 3.8+ required!")
        return False

def test_module_functions():
    """Test if main functions can be imported."""
    print_header("TESTING MODULE FUNCTIONS")
    
    tests = []
    
    # Test utils
    try:
        from src.utils import ensure_dirs
        print("  ✓ src.utils.ensure_dirs")
        tests.append(True)
    except Exception as e:
        print(f"  ✗ src.utils.ensure_dirs - {e}")
        tests.append(False)
    
    # Test download function
    try:
        from src.data.download_sentinel import download_sample_data
        print("  ✓ src.data.download_sentinel.download_sample_data")
        tests.append(True)
    except Exception as e:
        print(f"  ✗ src.data.download_sentinel - {e}")
        tests.append(False)
    
    # Test preprocess
    try:
        from src.data.preprocess import create_chips
        print("  ✓ src.data.preprocess.create_chips")
        tests.append(True)
    except Exception as e:
        print(f"  ✗ src.data.preprocess - {e}")
        tests.append(False)
    
    # Test change detection
    try:
        from src.detection.change_detection import compute_ndvi
        print("  ✓ src.detection.change_detection.compute_ndvi")
        tests.append(True)
    except Exception as e:
        print(f"  ✗ src.detection.change_detection - {e}")
        tests.append(False)
    
    # Test detector trainer
    try:
        from src.detection.detector_trainer import train_detector
        print("  ✓ src.detection.detector_trainer.train_detector")
        tests.append(True)
    except Exception as e:
        print(f"  ✗ src.detection.detector_trainer - {e}")
        tests.append(False)
    
    if all(tests):
        print("\n✓ All module functions can be imported")
        return True
    else:
        print("\n⚠️  Some functions failed to import")
        return False

def main():
    """Run all tests."""
    print("""
    ╔══════════════════════════════════════════════════════════╗
    ║  SATELLITE INTRUSION DETECTION - SYSTEM TEST            ║
    ╚══════════════════════════════════════════════════════════╝
    """)
    
    tests = {
        "Python Version": test_python_version(),
        "Package Imports": test_imports(),
        "Directory Structure": test_directories(),
        "Module Functions": test_module_functions(),
        "Sample Data": test_sample_data()
    }
    
    # Summary
    print_header("TEST SUMMARY")
    
    passed = sum(tests.values())
    total = len(tests)
    
    for test_name, result in tests.items():
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"  {status:8s} | {test_name}")
    
    print(f"\n📊 Overall: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n" + "="*70)
        print("  🎉 ALL TESTS PASSED! SYSTEM READY!")
        print("="*70)
        print("\n🚀 NEXT STEPS:")
        print("  1. Download data: python src/data/download_sentinel.py")
        print("  2. Process data:  python src/data/preprocess.py")
        print("  3. Run detection: python src/detection/change_detection.py")
        print("  4. Launch dashboard: streamlit run src/dashboard/app.py")
        print()
        return 0
    else:
        print("\n" + "="*70)
        print("  ⚠️  SOME TESTS FAILED")
        print("="*70)
        print("\n💡 FIX ISSUES:")
        if not tests["Python Version"]:
            print("  - Install Python 3.8+")
        if not tests["Package Imports"]:
            print("  - Run: pip install -r requirements.txt")
        if not tests["Directory Structure"]:
            print("  - Run: python -c \"from src.utils import ensure_dirs; ensure_dirs()\"")
        if not tests["Sample Data"]:
            print("  - Run: python src/data/download_sentinel.py")
        print()
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
