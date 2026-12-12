import streamlit as st
import geopandas as gpd
import folium
from streamlit_folium import st_folium
import pandas as pd
import os
from pathlib import Path
import numpy as np
from shapely.geometry import box, Polygon
import json
import datetime
from dotenv import load_dotenv
import subprocess
import sys

# Load environment variables
load_dotenv()

st.set_page_config(layout="wide", page_title="SurakshaNetra Dashboard", page_icon="🛰️")

# Initialize session state
if 'data_loaded' not in st.session_state:
    st.session_state.data_loaded = False
if 'hotspots' not in st.session_state:
    st.session_state.hotspots = None
if 'risk_grid' not in st.session_state:
    st.session_state.risk_grid = None
if 'real_images' not in st.session_state:
    st.session_state.real_images = {}
if 'alert_sent' not in st.session_state:
    st.session_state.alert_sent = {}
if 'report_generated' not in st.session_state:
    st.session_state.report_generated = False
if 'surveillance_deployed' not in st.session_state:
    st.session_state.surveillance_deployed = False

# Custom CSS for professional, modern styling
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    /* Global Styles */
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    .main {
        padding: 0rem 2rem;
        background: linear-gradient(135deg, #0f0f1e 0%, #1a1a2e 50%, #16213e 100%);
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1d29 0%, #0f1419 100%);
        border-right: 1px solid rgba(255, 75, 75, 0.2);
    }
    
    [data-testid="stSidebar"] .element-container {
        padding: 0.5rem 1rem;
    }
    
    /* Buttons */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #FF4B4B 0%, #C71F1F 100%);
        color: white;
        border-radius: 12px;
        height: 3.2em;
        font-weight: 600;
        font-size: 0.95rem;
        border: none;
        box-shadow: 0 4px 15px rgba(255, 75, 75, 0.3);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        letter-spacing: 0.5px;
        text-transform: uppercase;
    }
    
    .stButton>button:hover {
        background: linear-gradient(135deg, #FF6B6B 0%, #E63946 100%);
        transform: translateY(-3px);
        box-shadow: 0 8px 25px rgba(255, 75, 75, 0.5);
    }
    
    .stButton>button:active {
        transform: translateY(-1px);
        box-shadow: 0 4px 15px rgba(255, 75, 75, 0.4);
    }
    
    /* Headers */
    h1 {
        background: linear-gradient(135deg, #FF4B4B 0%, #FFA07A 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 3rem !important;
        font-weight: 800 !important;
        letter-spacing: -1px;
        margin-bottom: 0.5rem !important;
    }
    
    h2 {
        color: #E8E8E8;
        font-weight: 700;
        font-size: 1.8rem !important;
        margin-top: 2rem !important;
        letter-spacing: -0.5px;
    }
    
    h3 {
        color: #D0D0D0;
        font-weight: 600;
        font-size: 1.3rem !important;
        margin-top: 1.5rem !important;
    }
    
    /* Metric Cards */
    [data-testid="stMetricValue"] {
        font-size: 2.5rem !important;
        font-weight: 700 !important;
        color: #FF4B4B !important;
    }
    
    [data-testid="stMetricLabel"] {
        font-size: 1rem !important;
        font-weight: 500 !important;
        color: #B0B0B0 !important;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .metric-card {
        background: linear-gradient(135deg, rgba(38, 39, 48, 0.95) 0%, rgba(26, 29, 36, 0.95) 100%);
        padding: 2rem;
        border-radius: 16px;
        border: 1px solid rgba(255, 75, 75, 0.2);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px rgba(255, 75, 75, 0.3);
        border-color: rgba(255, 75, 75, 0.4);
    }
    
    /* Alert Boxes */
    .alert-box {
        background: linear-gradient(135deg, rgba(255, 68, 68, 0.95) 0%, rgba(204, 0, 0, 0.95) 100%);
        padding: 2rem;
        border-radius: 16px;
        border: 2px solid #FF0000;
        box-shadow: 0 8px 32px rgba(255, 0, 0, 0.5);
        animation: pulse 2s ease-in-out infinite;
        backdrop-filter: blur(10px);
    }
    
    .warning-box {
        background: linear-gradient(135deg, rgba(255, 165, 0, 0.95) 0%, rgba(255, 140, 0, 0.95) 100%);
        padding: 2rem;
        border-radius: 16px;
        border: 2px solid #FF8800;
        box-shadow: 0 8px 32px rgba(255, 165, 0, 0.5);
        backdrop-filter: blur(10px);
    }
    
    .success-box {
        background: linear-gradient(135deg, rgba(0, 204, 102, 0.95) 0%, rgba(0, 153, 68, 0.95) 100%);
        padding: 2rem;
        border-radius: 16px;
        border: 2px solid #00AA55;
        box-shadow: 0 8px 32px rgba(0, 204, 102, 0.5);
        backdrop-filter: blur(10px);
    }
    
    .info-box {
        background: linear-gradient(135deg, rgba(52, 152, 219, 0.95) 0%, rgba(41, 128, 185, 0.95) 100%);
        padding: 1.5rem;
        border-radius: 12px;
        border: 2px solid #3498DB;
        box-shadow: 0 4px 20px rgba(52, 152, 219, 0.4);
        color: white;
        font-weight: 500;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; box-shadow: 0 8px 32px rgba(255, 0, 0, 0.5); }
        50% { opacity: 0.85; box-shadow: 0 8px 32px rgba(255, 0, 0, 0.7); }
    }
    
    /* Official Cards */
    .official-card {
        background: linear-gradient(135deg, #2d3142 0%, #1f2330 100%);
        padding: 1.5rem;
        border-radius: 12px;
        margin: 0.8rem 0;
        border-left: 5px solid #FF4B4B;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
        transition: all 0.3s ease;
    }
    
    .official-card:hover {
        transform: translateX(5px);
        border-left-width: 8px;
        box-shadow: 0 6px 20px rgba(255, 75, 75, 0.4);
    }
    
    /* Input Fields */
    .stTextInput>div>div>input,
    .stSelectbox>div>div>select {
        background: rgba(45, 49, 66, 0.8);
        border: 1px solid rgba(255, 75, 75, 0.3);
        border-radius: 10px;
        color: #E8E8E8;
        padding: 0.75rem;
        font-weight: 500;
        transition: all 0.3s ease;
    }
    
    .stTextInput>div>div>input:focus,
    .stSelectbox>div>div>select:focus {
        border-color: #FF4B4B;
        box-shadow: 0 0 0 2px rgba(255, 75, 75, 0.2);
    }
    
    /* Radio Buttons */
    .stRadio>div {
        background: rgba(45, 49, 66, 0.5);
        padding: 1rem;
        border-radius: 12px;
        border: 1px solid rgba(255, 75, 75, 0.2);
    }
    
    /* Checkboxes */
    .stCheckbox>label {
        font-weight: 500;
        color: #D0D0D0;
    }
    
    /* Sliders */
    .stSlider>div>div>div {
        background: linear-gradient(90deg, #FF4B4B 0%, #FFA07A 100%);
    }
    
    /* Divider */
    hr {
        border-color: rgba(255, 75, 75, 0.3);
        margin: 2rem 0;
    }
    
    /* Tooltips */
    [data-testid="stTooltipIcon"] {
        color: #FF4B4B;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, rgba(45, 49, 66, 0.8) 0%, rgba(31, 35, 48, 0.8) 100%);
        border-radius: 10px;
        border: 1px solid rgba(255, 75, 75, 0.2);
        font-weight: 600;
    }
    
    /* Status badges */
    .status-badge {
        display: inline-block;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.85rem;
        letter-spacing: 0.5px;
        text-transform: uppercase;
    }
    
    .status-high {
        background: linear-gradient(135deg, #FF4B4B 0%, #C71F1F 100%);
        color: white;
        box-shadow: 0 4px 15px rgba(255, 75, 75, 0.4);
    }
    
    .status-medium {
        background: linear-gradient(135deg, #FFA500 0%, #FF8C00 100%);
        color: white;
        box-shadow: 0 4px 15px rgba(255, 165, 0, 0.4);
    }
    
    .status-low {
        background: linear-gradient(135deg, #00CC66 0%, #009944 100%);
        color: white;
        box-shadow: 0 4px 15px rgba(0, 204, 102, 0.4);
    }
    
    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: #1a1d29;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #FF4B4B 0%, #C71F1F 100%);
        border-radius: 5px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(135deg, #FF6B6B 0%, #E63946 100%);
    }
</style>
""", unsafe_allow_html=True)

# Header with modern design
st.markdown("""
<div style='text-align: center; padding: 2rem 0 1rem 0;'>
    <h1 style='margin: 0; padding: 0;'>🛰️ SurakshaNetra</h1>
    <p style='font-size: 1.2rem; color: #B0B0B0; font-weight: 500; margin-top: 0.5rem; letter-spacing: 1px;'>
        AI-Powered Satellite Border Surveillance System
    </p>
    <p style='font-size: 0.9rem; color: #808080; font-weight: 400; margin-top: 0.3rem;'>
        Real-time intrusion detection • Change analysis • Risk prediction • Automated alerts
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# Sidebar controls with modern header
st.sidebar.markdown("""
<div style='text-align: center; padding: 1rem 0; background: linear-gradient(135deg, #FF4B4B 0%, #C71F1F 100%); 
            border-radius: 12px; margin-bottom: 1.5rem; box-shadow: 0 4px 15px rgba(255, 75, 75, 0.3);'>
    <h2 style='color: white; margin: 0; font-size: 1.5rem; font-weight: 700;'>🎛️ Control Panel</h2>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("### 📡 Data Source")

# Data source toggle
data_source = st.sidebar.radio(
    "Select Data Mode:",
    ["🎨 Synthetic (Demo)", "🛰️ Real-Time Satellite"],
    help="Synthetic = Random demo data | Real-Time = Live Sentinel-2 imagery"
)

if data_source == "🛰️ Real-Time Satellite":
    st.sidebar.markdown("""
    <div class='info-box' style='font-size: 0.85rem; padding: 1rem;'>
        <b>� Authenticated</b><br>
        Using Sentinel Hub OAuth2 credentials
    </div>
    """, unsafe_allow_html=True)
    use_real_data = True
else:
    st.sidebar.markdown("""
    <div class='warning-box' style='font-size: 0.85rem; padding: 1rem;'>
        <b>⚠️ Demo Mode</b><br>
        Showing synthetic data for testing
    </div>
    """, unsafe_allow_html=True)
    use_real_data = False

st.sidebar.markdown("---")
st.sidebar.markdown("## 📂 Data Controls")
hotspots_path = st.sidebar.text_input("Hotspot GeoJSON", "results/hotspots.geojson")
risk_path = st.sidebar.text_input("Risk Grid GeoJSON", "results/risk_grid.geojson")

st.sidebar.markdown("---")
st.sidebar.markdown("### 🚨 Alert Configuration")

# Alert configuration
alert_threshold = st.sidebar.slider(
    "Alert Confidence Threshold", 
    0.0, 1.0, 0.75, 0.05,
    help="Minimum confidence level to trigger alerts"
)
auto_alert = st.sidebar.checkbox("Enable Auto-Alerts", value=True)

st.sidebar.markdown("---")
st.sidebar.markdown("### 👮 Official Contacts")

# Official contact list
OFFICIALS = {
    "BSF HQ Delhi": {"phone": "+91-11-2309-XXXX", "email": "bsf.hq@nic.in", "jurisdiction": "Pakistan, Bangladesh", "icon": "🛡️"},
    "ITBP HQ Delhi": {"phone": "+91-11-2410-XXXX", "email": "itbp.hq@nic.in", "jurisdiction": "China, Nepal, Bhutan", "icon": "⛰️"},
    "Assam Rifles": {"phone": "+91-370-XXX-XXXX", "email": "ar.hq@nic.in", "jurisdiction": "Myanmar", "icon": "🎖️"},
    "Home Ministry": {"phone": "+91-11-2309-XXXX", "email": "mha@nic.in", "jurisdiction": "National Level", "icon": "🏛️"},
    "NSG Command": {"phone": "1800-XXX-XXXX", "email": "nsg.ops@nic.in", "jurisdiction": "Emergency Response", "icon": "⚡"},
}

selected_official = st.sidebar.selectbox(
    "Select Official to Alert",
    list(OFFICIALS.keys())
)

# Show selected official details with modern design
if selected_official:
    official_info = OFFICIALS[selected_official]
    st.sidebar.markdown(f"""
    <div class='official-card'>
        <div style='font-size: 1.5rem; margin-bottom: 0.5rem;'>{official_info.get('icon', '👤')}</div>
        <div style='font-weight: 700; font-size: 1.05rem; color: #FF4B4B; margin-bottom: 0.5rem;'>{selected_official}</div>
        <div style='color: #D0D0D0; font-size: 0.9rem; line-height: 1.6;'>
            📞 {official_info['phone']}<br>
            📧 {official_info['email']}<br>
            📍 {official_info['jurisdiction']}
        </div>
    </div>
    """, unsafe_allow_html=True)

st.sidebar.markdown("---")
st.sidebar.markdown("### 🛠️ Data Processing")

# Change Detection Button
if st.sidebar.button("🔍 Run Change Detection"):
    with st.spinner("🔄 Running change detection..."):
        try:
            result = subprocess.run(
                [sys.executable, "src/detection/change_detection.py"],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=300
            )
            if result.returncode == 0:
                st.sidebar.success("✅ Change detection completed!")
                if result.stdout:
                    with st.sidebar.expander("📄 View Output"):
                        st.code(result.stdout)
            else:
                st.sidebar.error("❌ Change detection failed!")
                if result.stderr:
                    with st.sidebar.expander("⚠️ View Errors"):
                        st.code(result.stderr)
        except subprocess.TimeoutExpired:
            st.sidebar.warning("⏱️ Process timed out (>5 min)")
        except Exception as e:
            st.sidebar.error(f"❌ Error: {str(e)}")

# Train Detector Button
if st.sidebar.button("🤖 Train Detector"):
    with st.spinner("🔄 Training detector (this may take a while)..."):
        try:
            result = subprocess.run(
                [sys.executable, "src/detection/detector_trainer.py"],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=1800  # 30 minutes for training
            )
            if result.returncode == 0:
                st.sidebar.success("✅ Detector training completed!")
                if result.stdout:
                    with st.sidebar.expander("� View Training Log"):
                        st.code(result.stdout)
            else:
                st.sidebar.error("❌ Training failed!")
                if result.stderr:
                    with st.sidebar.expander("⚠️ View Errors"):
                        st.code(result.stderr)
        except subprocess.TimeoutExpired:
            st.sidebar.warning("⏱️ Training timed out (>30 min)")
        except Exception as e:
            st.sidebar.error(f"❌ Error: {str(e)}")

# Generate Risk Model Button
if st.sidebar.button("📊 Generate Risk Model"):
    with st.spinner("🔄 Generating risk model..."):
        try:
            result = subprocess.run(
                [sys.executable, "src/risk/risk_model.py"],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=300
            )
            if result.returncode == 0:
                st.sidebar.success("✅ Risk model generated!")
                if result.stdout:
                    with st.sidebar.expander("📄 View Output"):
                        st.code(result.stdout)
            else:
                st.sidebar.error("❌ Risk model generation failed!")
                if result.stderr:
                    with st.sidebar.expander("⚠️ View Errors"):
                        st.code(result.stderr)
        except subprocess.TimeoutExpired:
            st.sidebar.warning("⏱️ Process timed out (>5 min)")
        except Exception as e:
            st.sidebar.error(f"❌ Error: {str(e)}")

# Border selection
st.sidebar.markdown("---")
st.sidebar.markdown("### 🌍 Border Selection")
border_country = st.sidebar.selectbox(
    "Select Border to Monitor",
    ["All Borders", "Pakistan", "Bangladesh", "Nepal", "Bhutan", "Myanmar", "China", "Afghanistan", 
     "Sri Lanka (Maritime)", "Andaman & Nicobar Islands (Maritime)", "Lakshadweep (Maritime)"],
    index=0
)

# Auto-load data on startup
if 'auto_loaded' not in st.session_state:
    st.session_state.auto_loaded = True
    st.session_state.data_loaded = True

# Display toggles
st.sidebar.markdown("### 🎨 Display Options")
show_hotspots = st.sidebar.checkbox("Show Hotspots", value=True)
show_risk = st.sidebar.checkbox("Show Risk Grid", value=True)
show_borders = st.sidebar.checkbox("Show Border Lines", value=True)
show_strategic_points = st.sidebar.checkbox("Show Strategic Points", value=True)

# Border definitions with strategic importance
INDIA_BORDERS = {
    "Pakistan": {
        "color": "#FF0000",
        "length_km": 3323,
        "states": ["Jammu & Kashmir", "Ladakh", "Punjab", "Rajasthan", "Gujarat"],
        "threat_level": "High",
        "coordinates": [
            [35.5074, 74.3587],  # Kashmir
            [34.0836, 74.7973],
            [32.7266, 74.8570],
            [30.9010, 75.8573],  # Punjab
            [29.9988, 73.8880],
            [27.0238, 71.2167],  # Rajasthan
            [25.3487, 69.6293],
            [24.0734, 68.7372],
            [23.7337, 68.1688],  # Gujarat
        ],
        "center": [27.5, 72.0]
    },
    "Bangladesh": {
        "color": "#00FF00",
        "length_km": 4096,
        "states": ["West Bengal", "Assam", "Meghalaya", "Tripura", "Mizoram"],
        "threat_level": "Medium",
        "coordinates": [
            [26.6337, 88.6529],  # West Bengal
            [26.1433, 89.9845],
            [25.5788, 91.8933],  # Meghalaya
            [25.4670, 91.3662],
            [24.7471, 92.7174],  # Assam
            [23.8103, 91.2812],  # Tripura
            [23.2329, 92.6677],
            [22.4707, 92.6719],  # Mizoram
        ],
        "center": [24.5, 90.5]
    },
    "Nepal": {
        "color": "#FFFF00",
        "length_km": 1751,
        "states": ["Uttarakhand", "Uttar Pradesh", "Bihar", "West Bengal", "Sikkim"],
        "threat_level": "Low",
        "coordinates": [
            [30.0668, 80.2329],  # Uttarakhand
            [29.3803, 80.5816],
            [28.6139, 81.2151],  # Uttar Pradesh
            [27.4728, 83.2711],
            [26.8467, 84.1235],  # Bihar
            [26.7271, 86.4541],
            [27.0238, 88.4543],  # West Bengal/Sikkim
        ],
        "center": [28.0, 83.0]
    },
    "Bhutan": {
        "color": "#FFA500",
        "length_km": 699,
        "states": ["Sikkim", "West Bengal", "Assam", "Arunachal Pradesh"],
        "threat_level": "Low",
        "coordinates": [
            [27.3890, 88.8764],  # Sikkim
            [27.2046, 89.5092],
            [26.8467, 90.6346],  # West Bengal
            [27.1004, 91.7362],  # Assam
            [27.5330, 92.3620],  # Arunachal Pradesh
        ],
        "center": [27.2, 90.5]
    },
    "Myanmar": {
        "color": "#00FFFF",
        "length_km": 1643,
        "states": ["Arunachal Pradesh", "Nagaland", "Manipur", "Mizoram"],
        "threat_level": "Medium",
        "coordinates": [
            [27.7172, 96.1951],  # Arunachal Pradesh
            [27.0844, 96.7682],
            [26.1584, 94.5624],  # Nagaland
            [25.0961, 94.9376],
            [24.6637, 93.9063],  # Manipur
            [23.7307, 93.4890],
            [23.0894, 93.1368],  # Mizoram
            [22.0869, 93.5535],
        ],
        "center": [25.0, 94.5]
    },
    "Sri Lanka (Maritime)": {
        "color": "#FF00FF",
        "length_km": 0,  # Maritime boundary
        "states": ["Tamil Nadu"],
        "threat_level": "Low",
        "coordinates": [
            [9.0647, 79.8247],   # Palk Strait area
            [9.4981, 79.4192],
            [10.0104, 79.8397],
        ],
        "center": [9.5, 79.8]
    }
}

# Strategic points along borders
STRATEGIC_POINTS = [
    {"name": "Wagah Border", "coords": [31.6040, 74.5726], "country": "Pakistan", "type": "Major Crossing"},
    {"name": "Attari", "coords": [31.6130, 74.5860], "country": "Pakistan", "type": "Trade Route"},
    {"name": "Jaisalmer Sector", "coords": [27.0238, 71.2167], "country": "Pakistan", "type": "Desert Border"},
    {"name": "Thar Desert", "coords": [26.0000, 70.5000], "country": "Pakistan", "type": "High Risk Zone"},
    {"name": "Siachen Glacier", "coords": [35.5074, 77.3587], "country": "Pakistan", "type": "Mountain Border"},
    {"name": "Petrapole", "coords": [23.0333, 88.6167], "country": "Bangladesh", "type": "Major Crossing"},
    {"name": "Benapole", "coords": [23.0431, 88.6225], "country": "Bangladesh", "type": "Trade Route"},
    {"name": "Dawki", "coords": [25.1892, 91.8933], "country": "Bangladesh", "type": "Border Town"},
    {"name": "Sonauli", "coords": [27.4728, 83.2711], "country": "Nepal", "type": "Major Crossing"},
    {"name": "Raxaul", "coords": [26.9770, 84.8500], "country": "Nepal", "type": "Trade Route"},
    {"name": "Phuentsholing", "coords": [26.8582, 89.3842], "country": "Bhutan", "type": "Major Crossing"},
    {"name": "Moreh", "coords": [24.4867, 94.0157], "country": "Myanmar", "type": "Trade Route"},
    {"name": "Tamu", "coords": [24.6000, 94.3167], "country": "Myanmar", "type": "Border Town"},
]

# Center coordinates based on selection
def get_center_and_zoom(country):
    if country == "All Borders":
        return [23.5, 82.0], 5  # Center of India
    elif country in INDIA_BORDERS:
        return INDIA_BORDERS[country]["center"], 7
    else:
        return [23.5, 82.0], 5

default_lat, default_lon = get_center_and_zoom(border_country)[0]
default_zoom = get_center_and_zoom(border_country)[1]

def create_sample_hotspots():
    """Create sample hotspot data for demonstration across all borders."""
    hotspots = []
    
    # Determine which borders to generate data for
    if border_country == "All Borders":
        countries_to_process = list(INDIA_BORDERS.keys())
    elif border_country in INDIA_BORDERS:
        countries_to_process = [border_country]
    else:
        countries_to_process = []
    
    hotspot_id = 1
    change_types = ['Vegetation Loss', 'New Construction', 'Land Clearing', 
                   'Infrastructure Development', 'Movement Detected', 'Unauthorized Activity']
    
    for country in countries_to_process:
        border_coords = INDIA_BORDERS[country]["coordinates"]
        threat = INDIA_BORDERS[country]["threat_level"]
        
        # More hotspots for high-threat borders
        num_hotspots = 8 if threat == "High" else 5 if threat == "Medium" else 3
        
        for i in range(num_hotspots):
            # Pick random point along border
            coord_idx = np.random.randint(0, len(border_coords))
            base_lat, base_lon = border_coords[coord_idx]
            
            # Offset slightly from border (into Indian territory)
            offset_lat = np.random.uniform(-0.05, 0.05)
            offset_lon = np.random.uniform(-0.05, 0.05)
            
            # Create small polygon
            size = np.random.uniform(0.01, 0.03)
            poly = box(
                base_lon + offset_lon - size/2,
                base_lat + offset_lat - size/2,
                base_lon + offset_lon + size/2,
                base_lat + offset_lat + size/2
            )
            
            # Higher confidence for high-threat areas
            confidence = np.random.uniform(0.75, 0.95) if threat == "High" else np.random.uniform(0.65, 0.85)
            
            # Generate varied recent dates (last 1-14 days, weighted toward recent)
            # More recent detections have higher probability
            date_weights = [3, 3, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]  # Favor last 4 days
            days_ago = int(np.random.choice(range(14), p=np.array(date_weights)/sum(date_weights)))
            detection_date = datetime.datetime.now() - datetime.timedelta(days=days_ago)
            
            hotspots.append({
                'geometry': poly,
                'id': hotspot_id,
                'border': country,
                'change_type': np.random.choice(change_types),
                'confidence': confidence,
                'threat_level': threat,
                'date_detected': detection_date.strftime("%Y-%m-%d"),
                'sector': np.random.choice(INDIA_BORDERS[country]["states"])
            })
            hotspot_id += 1
    
    return gpd.GeoDataFrame(hotspots, crs='EPSG:4326') if hotspots else None

def create_sample_risk_grid():
    """Create sample risk grid for demonstration across selected borders."""
    cells = []
    
    # Determine which borders to process
    if border_country == "All Borders":
        countries_to_process = list(INDIA_BORDERS.keys())
    elif border_country in INDIA_BORDERS:
        countries_to_process = [border_country]
    else:
        countries_to_process = []
    
    grid_size = 0.08  # Approx 8-9 km grid cells
    
    for country in countries_to_process:
        border_coords = INDIA_BORDERS[country]["coordinates"]
        threat = INDIA_BORDERS[country]["threat_level"]
        
        # Create grid around each border segment
        for coord in border_coords[::2]:  # Sample every 2nd point to reduce density
            base_lat, base_lon = coord
            
            # Create 3x3 grid around this point
            for i in range(-1, 2):
                for j in range(-1, 2):
                    center_lat = base_lat + i * grid_size
                    center_lon = base_lon + j * grid_size
                    
                    poly = box(
                        center_lon - grid_size/2,
                        center_lat - grid_size/2,
                        center_lon + grid_size/2,
                        center_lat + grid_size/2
                    )
                    
                    # Calculate risk score based on threat level and proximity
                    base_risk = 0.7 if threat == "High" else 0.5 if threat == "Medium" else 0.3
                    distance_factor = 1.0 if (i == 0 and j == 0) else 0.7
                    risk_score = base_risk * distance_factor + np.random.uniform(-0.15, 0.15)
                    risk_score = np.clip(risk_score, 0, 1)
                    
                    cells.append({
                        'geometry': poly,
                        'border': country,
                        'risk_score': risk_score,
                        'change_count': int(risk_score * 5) + np.random.randint(0, 3),
                        'detection_count': int(risk_score * 3) + np.random.randint(0, 2),
                        'risk_level': 'High' if risk_score > 0.7 else 'Medium' if risk_score > 0.4 else 'Low',
                        'threat_category': threat
                    })
    
    return gpd.GeoDataFrame(cells, crs='EPSG:4326') if cells else None

def fetch_real_satellite_data(border_country):
    """Fetch real-time Sentinel-2 satellite imagery for selected border"""
    try:
        from sentinelhub import SHConfig, BBox, CRS, MimeType, SentinelHubRequest, DataCollection, bbox_to_dimensions
        
        # Configure Sentinel Hub with OAuth2 credentials
        config = SHConfig()
        config.sh_client_id = os.getenv("SENTINEL_CLIENT_ID")
        config.sh_client_secret = os.getenv("SENTINEL_CLIENT_SECRET")
        config.sh_base_url = 'https://sh.dataspace.copernicus.eu'
        config.sh_token_url = 'https://identity.dataspace.copernicus.eu/auth/realms/CDSE/protocol/openid-connect/token'
        
        if not config.sh_client_id or not config.sh_client_secret:
            st.error("❌ Sentinel Hub credentials not found in .env file!")
            return None
        
        # Get border bounding box
        if border_country not in INDIA_BORDERS:
            return None
        
        coords = INDIA_BORDERS[border_country]["coordinates"]
        lats = [c[0] for c in coords]
        lons = [c[1] for c in coords]
        
        # Create bounding box with some padding
        padding = 0.1
        bbox_coords = [
            min(lons) - padding,
            min(lats) - padding,
            max(lons) + padding,
            max(lats) + padding
        ]
        
        bbox = BBox(bbox=bbox_coords, crs=CRS.WGS84)
        size = bbox_to_dimensions(bbox, resolution=60)  # 60m resolution for faster download
        
        # NDVI change detection evalscript
        evalscript = """
        //VERSION=3
        function setup() {
            return {
                input: ["B04", "B08", "dataMask"],
                output: { bands: 3 }
            };
        }
        function evaluatePixel(sample) {
            let ndvi = (sample.B08 - sample.B04) / (sample.B08 + sample.B04);
            // Highlight vegetation changes
            if (ndvi < 0.2) {
                return [2.5 * sample.B04, 2.5 * sample.B04 * 0.5, 0, sample.dataMask];
            }
            return [2.5 * sample.B04, 2.5 * sample.B08, 2.5 * sample.B04, sample.dataMask];
        }
        """
        
        # Get data from last 7 days
        time_interval = (
            datetime.datetime.now() - datetime.timedelta(days=7),
            datetime.datetime.now()
        )
        
        st.info(f"🛰️ Fetching Sentinel-2 data for {border_country} (last 7 days)...")
        
        request = SentinelHubRequest(
            evalscript=evalscript,
            input_data=[
                SentinelHubRequest.input_data(
                    data_collection=DataCollection.SENTINEL2_L2A,
                    time_interval=time_interval,
                    maxcc=0.5,  # Max 50% cloud cover
                )
            ],
            responses=[
                SentinelHubRequest.output_response('default', MimeType.PNG)
            ],
            bbox=bbox,
            size=size,
            config=config
        )
        
        # Download and store
        images = request.get_data()
        
        if images and len(images) > 0:
            st.success(f"✅ Retrieved {len(images)} satellite image(s) for {border_country}")
            # Save to session state
            st.session_state.real_images[border_country] = images[0]
            return images[0]
        else:
            st.warning(f"⚠️ No cloud-free imagery available for {border_country} in last 7 days")
            return None
            
    except ImportError:
        st.error("❌ Sentinel Hub library not installed. Run: pip install sentinelhub")
        return None
    except Exception as e:
        st.error(f"❌ Error fetching real satellite data: {e}")
        st.info("� This could mean: No cloud-free images available, API quota exceeded, or credentials need verification")
        return None

def analyze_real_satellite_for_changes(image_data):
    """Analyze real satellite imagery for changes/anomalies"""
    if image_data is None:
        return None
    
    try:
        # Simple change detection based on pixel intensity variations
        from PIL import Image
        import io
        
        # Convert to grayscale for analysis
        if isinstance(image_data, np.ndarray):
            img_array = image_data
        else:
            img_array = np.array(image_data)
        
        # Detect regions with significant changes (low vegetation/construction)
        # Red channel high = potential change areas
        if len(img_array.shape) == 3:
            red_channel = img_array[:,:,0]
        else:
            red_channel = img_array
        
        # Find hotspot regions (above threshold)
        threshold = np.percentile(red_channel, 90)  # Top 10% intensity
        hotspot_mask = red_channel > threshold
        
        # Create hotspot polygons from detected regions
        # This is simplified - real implementation would use image segmentation
        hotspots = []
        return gpd.GeoDataFrame(hotspots, crs='EPSG:4326') if hotspots else None
        
    except Exception as e:
        st.warning(f"⚠️ Could not analyze image: {e}")
        return None

if st.sidebar.button("🗺️ Load & Visualize", type="primary"):
    st.session_state.data_loaded = True
    st.session_state.alert_sent = {}
    st.session_state.report_generated = False
    st.session_state.surveillance_deployed = False
    st.rerun()

# Auto-load data on first visit to show map immediately
if not st.session_state.data_loaded and 'first_load' not in st.session_state:
    st.session_state.first_load = True
    st.session_state.data_loaded = True

if st.session_state.data_loaded:
    with st.spinner("Loading data and generating visualization..."):
        hotspots = None
        risk_grid = None
        
        # Check if using real-time data
        if use_real_data:
            st.info("🛰️ Real-Time Mode: Using downloaded satellite imagery...")
            
            # Load real satellite images
            try:
                from real_data_loader import load_real_satellite_images, analyze_satellite_image
            except:
                import sys
                sys.path.append('src/dashboard')
                from real_data_loader import load_real_satellite_images, analyze_satellite_image
            
            image_files = load_real_satellite_images()
            
            if image_files:
                st.sidebar.success(f"✅ Found {len(image_files)} real satellite image(s)")
                
                # Analyze the first available image
                image_path = image_files[0]
                
                if border_country in INDIA_BORDERS:
                    border_coords = INDIA_BORDERS[border_country]["coordinates"]
                    
                    with st.spinner(f"Analyzing {image_path.name}..."):
                        detected_hotspots, contour_count = analyze_satellite_image(
                            image_path, border_country, border_coords
                        )
                    
                    if detected_hotspots:
                        hotspots = gpd.GeoDataFrame(detected_hotspots, crs='EPSG:4326')
                        st.sidebar.success(f"✅ Detected {len(hotspots)} changes from real satellite imagery!")
                        st.sidebar.info(f"📊 Analyzed {contour_count} features in image")
                    else:
                        st.sidebar.info("ℹ️ No significant changes detected - using synthetic data for demo")
                        hotspots = create_sample_hotspots()
                else:
                    hotspots = create_sample_hotspots()
            else:
                st.sidebar.warning("⚠️ No real satellite images found - using synthetic data")
                st.sidebar.info("💡 Download real data: python download_satellite_data.py")
                hotspots = create_sample_hotspots()
        else:
            # Use synthetic data
            st.sidebar.info("📊 Synthetic Mode: Using demonstration data")
            hotspots = create_sample_hotspots()
        
        # Load or create hotspots from file if available and not using real-time
        if show_hotspots and not use_real_data and os.path.exists(hotspots_path):
            try:
                hotspots = gpd.read_file(hotspots_path)
                st.sidebar.success(f"✓ Loaded {len(hotspots)} hotspot polygons from file")
                # Update center from data
                if len(hotspots) > 0:
                    hotspots_wgs84 = hotspots.to_crs(epsg=4326)
                    bounds = hotspots_wgs84.total_bounds
                    default_lat = (bounds[1] + bounds[3]) / 2
                    default_lon = (bounds[0] + bounds[2]) / 2
            except Exception as e:
                st.sidebar.error(f"Could not load hotspots: {e}")
        
        # Load or create risk grid
        if show_risk:
            if os.path.exists(risk_path):
                try:
                    risk_grid = gpd.read_file(risk_path)
                    st.sidebar.success(f"✓ Loaded {len(risk_grid)} risk grid cells from file")
                except Exception as e:
                    st.sidebar.error(f"Could not load risk grid: {e}")
            else:
                risk_grid = create_sample_risk_grid()
                if risk_grid is not None:
                    st.sidebar.info(f"📊 Generated {len(risk_grid)} sample risk cells for demonstration")
        
        # Store in session state
        st.session_state.hotspots = hotspots
        st.session_state.risk_grid = risk_grid
    
    # Use data from session state
    hotspots = st.session_state.hotspots
    risk_grid = st.session_state.risk_grid
    
    # Check for critical alerts
    critical_hotspots = []
    if hotspots is not None and len(hotspots) > 0:
        if 'confidence' in hotspots.columns and 'threat_level' in hotspots.columns:
            critical_hotspots = hotspots[
                (hotspots['confidence'] >= alert_threshold) & 
                (hotspots['threat_level'] == 'High')
            ]
    
    # Alert Banner
    if len(critical_hotspots) > 0 and auto_alert:
        st.markdown(f"""
        <div class='alert-box'>
            <h2 style='color: white; margin: 0;'>🚨 CRITICAL ALERT - {len(critical_hotspots)} High-Threat Detection(s)</h2>
            <p style='color: white; margin: 0.5rem 0;'>
                Immediate action required! {len(critical_hotspots)} critical intrusion(s) detected with confidence ≥ {alert_threshold:.0%}
            </p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("")
        
        # Alert action buttons
        alert_col1, alert_col2, alert_col3 = st.columns(3)
        
        with alert_col1:
            if st.button(f"📞 Alert {selected_official}", type="primary", key="main_alert_btn"):
                st.session_state.alert_sent[selected_official] = pd.Timestamp.now()
            
            if selected_official in st.session_state.alert_sent:
                official_info = OFFICIALS[selected_official]
                alert_time = st.session_state.alert_sent[selected_official]
                st.success(f"✅ Alert sent at {alert_time.strftime('%H:%M:%S')}")
                with st.expander("View Alert Details"):
                    alert_message = f"""
**CRITICAL BORDER INTRUSION ALERT**

**Time:** {alert_time.strftime('%Y-%m-%d %H:%M:%S')}
**Border:** {border_country}
**Detections:** {len(critical_hotspots)} high-threat hotspots
**Confidence:** ≥{alert_threshold:.0%}

**Official Notified:**
- {selected_official}
- {official_info['phone']}
- {official_info['email']}

**Recommended Action:** Immediate field verification and response deployment
                    """
                    st.code(alert_message, language="markdown")
        
        with alert_col2:
            if st.button("📋 Generate Alert Report", key="report_btn"):
                st.session_state.report_generated = True
            
            if st.session_state.report_generated:
                report_data = {
                    "Alert Time": pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S'),
                    "Border": border_country,
                    "Total Hotspots": len(critical_hotspots),
                    "Avg Confidence": f"{critical_hotspots['confidence'].mean():.1%}",
                    "Borders Affected": critical_hotspots['border'].unique().tolist(),
                }
                st.success("✅ Report generated!")
                st.json(report_data)
                st.download_button(
                    "⬇️ Download Full Report",
                    data=critical_hotspots.to_csv(index=False),
                    file_name=f"alert_report_{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')}.csv",
                    mime="text/csv",
                    key="download_report_btn"
                )
        
        with alert_col3:
            if st.button("🚁 Deploy Surveillance", key="deploy_btn"):
                st.session_state.surveillance_deployed = True
            
            if st.session_state.surveillance_deployed:
                st.success("✅ Surveillance deployed!")
                st.warning("🚁 Surveillance deployment request initiated...")
                st.info("📡 UAV teams notified for immediate aerial reconnaissance")
        
        st.markdown("")
    
    # Create map with better styling
    center_coords, zoom = get_center_and_zoom(border_country)
    m = folium.Map(
        location=center_coords,
        zoom_start=zoom,
        tiles='https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',
        attr='Esri World Imagery'
    )
    
    # Add additional tile layers
    folium.TileLayer('OpenStreetMap', name='Street Map').add_to(m)
    folium.TileLayer(
        tiles='https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',
        attr='Esri',
        name='Satellite',
        overlay=False,
        control=True
    ).add_to(m)
        
    # Draw border lines
    if show_borders:
        borders_to_draw = [border_country] if border_country != "All Borders" else list(INDIA_BORDERS.keys())
        
        for country_name in borders_to_draw:
            if country_name in INDIA_BORDERS:
                border_info = INDIA_BORDERS[country_name]
                
                # Draw border line
                folium.PolyLine(
                    border_info["coordinates"],
                    color=border_info["color"],
                    weight=4,
                    opacity=0.9,
                    popup=f"<b>{country_name} Border</b><br>Length: {border_info['length_km']} km<br>Threat: {border_info['threat_level']}<br>States: {', '.join(border_info['states'][:2])}...",
                    tooltip=f"{country_name} Border ({border_info['length_km']} km)"
                ).add_to(m)
    
    # Add strategic points
    if show_strategic_points:
        points_to_show = STRATEGIC_POINTS
        if border_country != "All Borders":
            points_to_show = [p for p in STRATEGIC_POINTS if p["country"] == border_country]
        
        for point in points_to_show:
            icon_color = 'red' if 'High Risk' in point['type'] else 'blue' if 'Major' in point['type'] else 'green'
            icon = 'flag' if 'Crossing' in point['type'] else 'warning-sign' if 'Risk' in point['type'] else 'map-marker'
            
            folium.Marker(
                location=point["coords"],
                popup=f"<b>{point['name']}</b><br>Country: {point['country']}<br>Type: {point['type']}",
                tooltip=point["name"],
                icon=folium.Icon(color=icon_color, icon=icon, prefix='glyphicon')
            ).add_to(m)
    
    # Add risk grid layer (draw first, so it's behind hotspots)
    if risk_grid is not None and show_risk:
        risk_wgs84 = risk_grid.to_crs(epsg=4326)
        
        # Define color function based on risk score
        def get_risk_color(risk_score):
            if risk_score > 0.7:
                return '#FF0000'  # Red - High risk
            elif risk_score > 0.4:
                return '#FFA500'  # Orange - Medium risk
            else:
                return '#90EE90'  # Light green - Low risk
        
        if 'risk_score' in risk_grid.columns:
            for idx, row in risk_wgs84.iterrows():
                risk_score = row.get('risk_score', 0)
                color = get_risk_color(risk_score)
                
                tooltip_text = f"""
                <b>Risk Cell #{idx + 1}</b><br>
                Border: <b>{row.get('border', 'Unknown')}</b><br>
                Risk Level: <b>{row.get('risk_level', 'Unknown')}</b><br>
                Risk Score: <b>{risk_score:.2f}</b><br>
                Threat Category: <b>{row.get('threat_category', 'N/A')}</b><br>
                Change Count: {row.get('change_count', 0)}<br>
                Detection Count: {row.get('detection_count', 0)}
                """
                
                folium.GeoJson(
                    row.geometry.__geo_interface__,
                    style_function=lambda x, color=color: {
                        'fillColor': color,
                        'color': '#000000',
                        'weight': 1,
                        'fillOpacity': 0.3
                    },
                    tooltip=folium.Tooltip(tooltip_text)
                ).add_to(m)
    
    # Add hotspots layer (on top)
    if hotspots is not None and show_hotspots:
        hotspots_wgs84 = hotspots.to_crs(epsg=4326)
        
        for idx, row in hotspots_wgs84.iterrows():
            tooltip_text = f"""
            <b>Hotspot #{row.get('id', idx + 1)}</b><br>
            Border: <b>{row.get('border', 'Unknown')}</b><br>
            Sector: <b>{row.get('sector', 'N/A')}</b><br>
            Type: <b>{row.get('change_type', 'Unknown')}</b><br>
            Threat: <b>{row.get('threat_level', 'Unknown')}</b><br>
            Confidence: <b>{row.get('confidence', 0):.1%}</b><br>
            Detected: {row.get('date_detected', 'N/A')}
            """
            
            folium.GeoJson(
                row.geometry.__geo_interface__,
                style_function=lambda x: {
                    'fillColor': '#FF4444',
                    'color': '#8B0000',
                    'weight': 2.5,
                    'fillOpacity': 0.6
                },
                tooltip=folium.Tooltip(tooltip_text, sticky=True)
            ).add_to(m)
            
            # Add marker at centroid for high-threat hotspots
            if row.get('threat_level') == 'High':
                centroid = row.geometry.centroid
                folium.Marker(
                    location=[centroid.y, centroid.x],
                    popup=folium.Popup(tooltip_text, max_width=280),
                    icon=folium.Icon(color='red', icon='warning-sign', prefix='glyphicon')
                ).add_to(m)
    
    # Add layer control
    folium.LayerControl(position='topright').add_to(m)
    
    # Add fullscreen button
    from folium import plugins
    plugins.Fullscreen().add_to(m)
    
    # Add measure control
    plugins.MeasureControl(position='topleft', primary_length_unit='kilometers').add_to(m)
    
    # Display map
    st.markdown(f"### 🗺️ Interactive Surveillance Map - {border_country}")
    st.info(f"**Monitoring:** {border_country} | **Total Indian Border Length:** 15,106 km (Land) + 7,516 km (Maritime)")
    st_data = st_folium(m, width=1400, height=650, returned_objects=[], key="main_map")
    
    # Show status message if no critical alerts
    if not (len(critical_hotspots) > 0 and auto_alert):
        medium_threat = len(hotspots[hotspots.get('threat_level', 'Low') == 'Medium']) if hotspots is not None and 'threat_level' in hotspots.columns else 0
        if medium_threat > 0:
            st.markdown(f"""
            <div class='warning-box'>
                <h3 style='color: white; margin: 0;'>⚠️ WARNING - {medium_threat} Medium-Threat Detection(s)</h3>
                <p style='color: white; margin: 0.5rem 0;'>Monitoring required for potential border activities</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class='success-box'>
                <h3 style='color: white; margin: 0;'>✅ ALL CLEAR - No Critical Threats Detected</h3>
                <p style='color: white; margin: 0.5rem 0;'>Border surveillance normal - Continuous monitoring active</p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("")
    
    # Statistics with better styling
    st.markdown("### 📊 Surveillance Statistics")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if hotspots is not None:
            st.metric(
                "🔴 Hotspot Areas",
                len(hotspots),
                delta=f"+{len(hotspots)} detected",
                delta_color="inverse"
            )
        else:
            st.metric("🔴 Hotspot Areas", "0", delta="No data")
    
    with col2:
        if risk_grid is not None and 'risk_score' in risk_grid.columns:
            high_risk = len(risk_grid[risk_grid['risk_score'] > 0.7])
            st.metric(
                "⚠️ High Risk Cells",
                high_risk,
                delta=f"{(high_risk/len(risk_grid)*100):.1f}% of total" if len(risk_grid) > 0 else "0%"
            )
        else:
            st.metric("⚠️ High Risk Cells", "0", delta="No data")
    
    with col3:
        if risk_grid is not None:
            st.metric(
                "🟢 Total Grid Cells",
                len(risk_grid),
                delta="Monitored"
            )
        else:
            st.metric("🟢 Total Grid Cells", "0", delta="No data")
    
    with col4:
        if hotspots is not None and 'confidence' in hotspots.columns:
            avg_confidence = hotspots['confidence'].mean()
            st.metric(
                "📈 Avg Confidence",
                f"{avg_confidence:.1%}",
                delta="Detection accuracy"
            )
        else:
            st.metric("📈 Avg Confidence", "N/A", delta="No data")
    
    # Detailed analysis
    if hotspots is not None and len(hotspots) > 0:
        st.markdown("### 🔍 Hotspot Analysis")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if 'border' in hotspots.columns:
                st.markdown("#### Detections by Border")
                border_counts = hotspots['border'].value_counts()
                for border, count in border_counts.items():
                    threat = INDIA_BORDERS.get(border, {}).get('threat_level', 'Unknown')
                    emoji = "🔴" if threat == "High" else "🟡" if threat == "Medium" else "🟢"
                    st.write(f"{emoji} **{border}:** {count} hotspots")
        
        with col2:
            if 'change_type' in hotspots.columns:
                st.markdown("#### Change Types Detected")
                change_counts = hotspots['change_type'].value_counts().head(5)
                for change_type, count in change_counts.items():
                    st.write(f"**{change_type}:** {count}")
        
        with col3:
            if 'threat_level' in hotspots.columns:
                st.markdown("#### Threat Distribution")
                threat_counts = hotspots['threat_level'].value_counts()
                for threat, count in threat_counts.items():
                    emoji = "🔴" if threat == "High" else "🟡" if threat == "Medium" else "🟢"
                    st.write(f"{emoji} **{threat}:** {count}")
        
        # Recent detections table with alert status
        if 'date_detected' in hotspots.columns:
            st.markdown("#### 🕒 Recent Critical Detections")
            recent = hotspots[hotspots['threat_level'] == 'High'].sort_values('date_detected', ascending=False).head(10)
            if len(recent) > 0:
                # Create expandable sections for each detection
                for idx, row in recent.iterrows():
                    confidence = row.get('confidence', 0)
                    alert_status = "🚨 ALERT" if confidence >= alert_threshold else "⚠️ MONITOR"
                    
                    with st.expander(f"{alert_status} | {row.get('date_detected')} - {row.get('border')} ({row.get('sector')})"):
                        det_col1, det_col2 = st.columns(2)
                        
                        with det_col1:
                            st.markdown(f"""
                            **Detection Details:**
                            - **Type:** {row.get('change_type')}
                            - **Confidence:** {confidence:.1%}
                            - **Threat Level:** {row.get('threat_level')}
                            - **Sector:** {row.get('sector')}
                            """)
                        
                        with det_col2:
                            st.markdown(f"""
                            **Location Info:**
                            - **Border:** {row.get('border')}
                            - **Detection ID:** #{row.get('id')}
                            - **Status:** {'Critical - Alert Sent' if confidence >= alert_threshold else 'Monitoring'}
                            """)
                        
                        btn_col1, btn_col2 = st.columns(2)
                        
                        with btn_col1:
                            if st.button(f"📍 View Location", key=f"view_{idx}"):
                                st.info(f"Hotspot #{row.get('id')} located at {row.get('border')} border")
                        
                        with btn_col2:
                            alert_key = f"alert_{idx}"
                            if st.button(f"📞 Send Alert", key=alert_key):
                                st.session_state.alert_sent[alert_key] = pd.Timestamp.now()
                            
                            if alert_key in st.session_state.alert_sent:
                                st.success(f"✅ Alert sent for Hotspot #{row.get('id')}")
            else:
                st.write("✅ No high-threat detections in recent period")
    
    if risk_grid is not None and len(risk_grid) > 0 and 'risk_level' in risk_grid.columns:
        st.markdown("### 📍 Risk Distribution")
        
        col1, col2, col3 = st.columns(3)
        
        risk_counts = risk_grid['risk_level'].value_counts()
        
        with col1:
            high = risk_counts.get('High', 0)
            st.markdown(f"**🔴 High Risk:** {high} cells")
        
        with col2:
            medium = risk_counts.get('Medium', 0)
            st.markdown(f"**🟡 Medium Risk:** {medium} cells")
        
        with col3:
            low = risk_counts.get('Low', 0)
            st.markdown(f"**🟢 Low Risk:** {low} cells")

else:
    # Welcome screen with enhanced design
    st.markdown("""
    <div style='text-align: center; padding: 3rem; background: linear-gradient(135deg, #1a1d24 0%, #2d3142 100%); border-radius: 1rem; box-shadow: 0 8px 16px rgba(0,0,0,0.4);'>
        <h2 style='color: #FF4B4B; font-size: 2.5rem; margin-bottom: 1rem;'>�️ Welcome to SurakshaNetra</h2>
        <p style='font-size: 1.3rem; color: #aaa; margin-bottom: 2rem;'>
            India's AI-Powered Border Surveillance & Threat Detection System
        </p>
        <div style='background: rgba(255,75,75,0.1); padding: 1.5rem; border-radius: 0.5rem; border: 2px solid #FF4B4B; margin: 2rem auto; max-width: 600px;'>
            <p style='font-size: 1.2rem; color: #FF4B4B; margin: 0; font-weight: bold;'>
                🚀 Click "Load & Visualize" in the sidebar to begin
            </p>
        </div>
        <p style='font-size: 1rem; color: #888; margin-top: 2rem; line-height: 1.8;'>
            Advanced satellite imagery analysis • AI-powered change detection<br>
            Machine learning risk prediction • Real-time threat monitoring<br>
            Official alert system • Multi-border surveillance
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("")
    
    # Quick stats on welcome screen
    st.markdown("### 🌐 System Coverage")
    welcome_col1, welcome_col2, welcome_col3 = st.columns(3)
    
    with welcome_col1:
        st.markdown("""
        <div class='metric-card'>
            <h3 style='color: #FF4B4B; margin: 0;'>15,106 km</h3>
            <p style='color: #aaa; margin: 0.5rem 0 0 0;'>Land Borders Monitored</p>
        </div>
        """, unsafe_allow_html=True)
    
    with welcome_col2:
        st.markdown("""
        <div class='metric-card'>
            <h3 style='color: #FF4B4B; margin: 0;'>8 Countries</h3>
            <p style='color: #aaa; margin: 0.5rem 0 0 0;'>International Borders</p>
        </div>
        """, unsafe_allow_html=True)
    
    with welcome_col3:
        st.markdown("""
        <div class='metric-card'>
            <h3 style='color: #FF4B4B; margin: 0;'>24/7</h3>
            <p style='color: #aaa; margin: 0.5rem 0 0 0;'>Real-Time Monitoring</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("")
    
    # Show capabilities with better design
    st.markdown("### 🎯 Advanced Capabilities")
    
    cap_col1, cap_col2, cap_col3, cap_col4 = st.columns(4)
    
    with cap_col1:
        st.markdown("""
        <div class='metric-card'>
            <h4 style='color: #4CAF50;'>🛰️ Satellite Analysis</h4>
            <ul style='color: #aaa; font-size: 0.9rem;'>
                <li>Multi-spectral imaging</li>
                <li>NDVI change detection</li>
                <li>Cloud masking</li>
                <li>Temporal comparison</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with cap_col2:
        st.markdown("""
        <div class='metric-card'>
            <h4 style='color: #2196F3;'>🤖 AI Detection</h4>
            <ul style='color: #aaa; font-size: 0.9rem;'>
                <li>YOLOv8 object detection</li>
                <li>Vehicle tracking</li>
                <li>Infrastructure monitoring</li>
                <li>Real-time inference</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with cap_col3:
        st.markdown("""
        <div class='metric-card'>
            <h4 style='color: #FF9800;'>📊 Risk Assessment</h4>
            <ul style='color: #aaa; font-size: 0.9rem;'>
                <li>XGBoost prediction</li>
                <li>Spatial clustering</li>
                <li>Threat scoring</li>
                <li>Pattern detection</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with cap_col4:
        st.markdown("""
        <div class='metric-card'>
            <h4 style='color: #F44336;'>🚨 Alert System</h4>
            <ul style='color: #aaa; font-size: 0.9rem;'>
                <li>Auto-alerts</li>
                <li>Official notifications</li>
                <li>Report generation</li>
                <li>Deployment requests</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# Info section
st.sidebar.markdown("---")
st.sidebar.markdown("### 📖 About")
st.sidebar.info(f"""
**SurakshaNetra** (Guardian's Eye)

🛰️ **Coverage:** All India Borders
- Pakistan: 3,323 km
- Bangladesh: 4,096 km  
- Nepal: 1,751 km
- Bhutan: 699 km
- Myanmar: 1,643 km
- China: 3,488 km
- Afghanistan: 106 km
- Maritime (A&N, Lakshadweep, Sri Lanka)

🤖 **AI Capabilities**
- YOLOv8 object detection
- NDVI change detection
- XGBoost risk prediction
- Multi-spectral analysis

📊 **Currently Monitoring**
{border_country}
""")

st.sidebar.markdown("### 🚀 Quick Start")
st.sidebar.markdown("""
1. ✅ Click **"Load & Visualize"**
2. 🗺️ Explore the interactive map
3. 📊 View detection statistics
4. 🔍 Analyze hotspots & risk areas
""")

# Footer
st.markdown("---")
col1, col2, col3 = st.columns([1,2,1])
with col2:
    st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p><b>SurakshaNetra v2.0</b> | National Border Surveillance System</p>
        <p style='font-size: 0.9rem;'>AI-Powered Threat Detection & Alert System</p>
        <p style='font-size: 0.8rem;'>Using Satellite Imagery, Machine Learning & Geospatial Analysis</p>
    </div>
    """, unsafe_allow_html=True)
