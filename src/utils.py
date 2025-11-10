# src/utils.py
import os
from pathlib import Path

def ensure_dirs():
    """Create necessary directories if they don't exist."""
    for d in ["data/raw", "data/processed", "data/aois", "results", "models"]:
        Path(d).mkdir(parents=True, exist_ok=True)
    print("✓ Directories created/verified")

if __name__ == "__main__":
    ensure_dirs()
