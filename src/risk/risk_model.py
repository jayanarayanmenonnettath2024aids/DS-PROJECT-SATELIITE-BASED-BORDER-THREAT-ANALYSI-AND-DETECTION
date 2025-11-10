# src/risk/risk_model.py
# -*- coding: utf-8 -*-
import geopandas as gpd
import pandas as pd
import numpy as np
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, classification_report
from shapely.geometry import box, Point
import pickle
import sys
import io

# Fix Windows console encoding for Unicode
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

def build_grid_features(hotspots_geojson, detections_csv, roads_geojson=None, grid_size_m=250):
    """
    Build spatial grid with features for risk modeling.
    
    Args:
        hotspots_geojson: Path to change detection hotspots GeoJSON
        detections_csv: Path to detector outputs CSV (lat, lon, timestamp, class)
        roads_geojson: Optional path to roads network GeoJSON
        grid_size_m: Grid cell size in meters
    
    Returns:
        GeoDataFrame with grid cells and features
    """
    # Simple approach: create bounding box & grid, count overlaps
    hotspot_gdf = gpd.read_file(hotspots_geojson).to_crs(epsg=3857)
    minx, miny, maxx, maxy = hotspot_gdf.total_bounds
    
    # create grid
    xs = np.arange(minx, maxx, grid_size_m)
    ys = np.arange(miny, maxy, grid_size_m)
    cells = []
    for x in xs:
        for y in ys:
            cells.append({'geometry': box(x, y, x+grid_size_m, y+grid_size_m)})
    
    grid = gpd.GeoDataFrame(cells, crs='epsg:3857')
    
    # compute change counts
    grid['change_count'] = grid.geometry.apply(lambda g: hotspot_gdf.intersects(g).sum())
    
    # COPILOT TODO: Complete detection count from CSV
    # - read detections CSV (columns: lat, lon, timestamp, class)
    # - project detections to EPSG:3857 and spatially join counts to each grid cell
    # - compute distance to nearest road if roads_geojson is provided
    
    # Placeholder: random detection counts
    grid['detection_count'] = np.random.poisson(0.5, len(grid))
    
    # Add road distance feature if provided
    if roads_geojson and os.path.exists(roads_geojson):
        # TODO: Implement road distance calculation
        grid['dist_to_road'] = np.random.uniform(0, 1000, len(grid))
    else:
        grid['dist_to_road'] = -1  # no road data
    
    # simple label: risk if change_count + detection_count > threshold
    grid['label'] = ((grid['change_count'] + grid['detection_count']) > 1).astype(int)
    
    return grid

def train_risk_model(grid_df, model_save_path="models/risk_model.pkl"):
    """
    Train XGBoost risk classification model.
    
    Args:
        grid_df: GeoDataFrame with grid features and labels
        model_save_path: Path to save trained model
    
    Returns:
        Trained model and AUC score
    """
    feature_cols = ['change_count', 'detection_count', 'dist_to_road']
    # Filter out invalid features
    feature_cols = [c for c in feature_cols if c in grid_df.columns]
    
    X = grid_df[feature_cols]
    y = grid_df['label']
    
    X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)
    
    dtrain = xgb.DMatrix(X_train, label=y_train)
    dval = xgb.DMatrix(X_val, label=y_val)
    
    params = {
        'objective': 'binary:logistic',
        'eval_metric': 'auc',
        'max_depth': 4,
        'eta': 0.1,
        'subsample': 0.8
    }
    
    bst = xgb.train(
        params,
        dtrain,
        num_boost_round=100,
        evals=[(dtrain, 'train'), (dval, 'val')],
        early_stopping_rounds=10,
        verbose_eval=20
    )
    
    preds = bst.predict(dval)
    auc = roc_auc_score(y_val, preds)
    print(f"\n[OK] Risk model AUC: {auc:.4f}")
    
    # Save model
    with open(model_save_path, 'wb') as f:
        pickle.dump(bst, f)
    print(f"[OK] Model saved to {model_save_path}")
    
    return bst, auc

def predict_risk(grid_df, model_path="models/risk_model.pkl"):
    """
    Predict risk scores for grid cells.
    
    Args:
        grid_df: GeoDataFrame with grid features
        model_path: Path to trained model
    
    Returns:
        GeoDataFrame with risk scores
    """
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    
    feature_cols = ['change_count', 'detection_count', 'dist_to_road']
    feature_cols = [c for c in feature_cols if c in grid_df.columns]
    
    X = grid_df[feature_cols]
    dmatrix = xgb.DMatrix(X)
    
    grid_df['risk_score'] = model.predict(dmatrix)
    grid_df['risk_class'] = (grid_df['risk_score'] > 0.5).astype(int)
    
    return grid_df

if __name__ == "__main__":
    import os
    
    hotspots = "results/hotspots.geojson"
    detections = "data/sim/detections.csv"
    
    if os.path.exists(hotspots):
        # Create dummy detections CSV if it doesn't exist
        if not os.path.exists(detections):
            os.makedirs("data/sim", exist_ok=True)
            dummy_df = pd.DataFrame({
                'lat': np.random.uniform(26.0, 28.0, 100),
                'lon': np.random.uniform(74.0, 76.0, 100),
                'timestamp': pd.date_range('2024-09-01', periods=100, freq='H'),
                'class': np.random.choice(['vehicle', 'person', 'tent'], 100)
            })
            dummy_df.to_csv(detections, index=False)
            print(f"[OK] Created dummy detections: {detections}")
        
        grid = build_grid_features(hotspots, detections)
        grid.to_file("results/risk_grid.geojson", driver="GeoJSON")
        print(f"[OK] Saved risk grid to results/risk_grid.geojson")
        
        model, auc = train_risk_model(grid)
    else:
        print(f"[WARNING] Hotspots file not found: {hotspots}")
        print("Run change detection first: python src/detection/change_detection.py")
