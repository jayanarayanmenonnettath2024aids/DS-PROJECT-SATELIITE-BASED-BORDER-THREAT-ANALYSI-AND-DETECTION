# 🎛️ DATA SOURCE TOGGLE - User Guide

## ✅ **NEW FEATURE: Choose Between Synthetic and Real-Time Data!**

---

## 📍 **How to Use:**

### **Step 1: Open Dashboard**
```bash
cd satellite-intrusion
streamlit run src/dashboard/app.py
```

Open: **http://localhost:8509**

---

### **Step 2: Select Data Mode in Sidebar**

You'll see at the top of the sidebar:

```
🎛️ Data Source
○ 🎨 Synthetic (Demo)
○ 🛰️ Real-Time Satellite
```

---

## 🎨 **Option 1: Synthetic (Demo) Mode**

**What it does:**
- Generates random demonstration data
- Shows simulated intrusion hotspots
- Perfect for testing UI and alerts

**Use when:**
- Testing the system
- Demonstrating features
- No internet connection needed
- Quick visualization

**Data shown:**
- ❌ Random polygons (not real detections)
- ❌ Simulated confidence scores
- ❌ Fake dates and change types

---

## 🛰️ **Option 2: Real-Time Satellite Mode**

**What it does:**
- Fetches LIVE Sentinel-2 satellite imagery
- Downloads last 7 days of cloud-free images
- Analyzes for vegetation changes and anomalies
- Uses your Sentinel Hub credentials from .env

**Use when:**
- You want REAL satellite data
- Monitoring actual border changes
- Credentials are configured
- Internet connection available

**Data shown:**
- ✅ Real Sentinel-2 imagery (10-60m resolution)
- ✅ Actual NDVI (vegetation) analysis
- ✅ Cloud-free images (< 50% cloud cover)
- ✅ Recent data (last 7 days)

---

## 🔑 **Requirements for Real-Time Mode:**

### **1. Credentials Already Configured! ✅**

### **2. Internet connection**
- Needs to connect to Copernicus DataSpace

### **3. Cloud-free imagery available**
- If no images found in last 7 days, falls back to synthetic

---

## 📊 **What You'll See:**

### **Synthetic Mode:**
```
⚠️ Showing synthetic demo data
📊 Synthetic Mode: Using demonstration data
📊 Generated 25 sample hotspots for demonstration
```

### **Real-Time Mode:**
```
🔑 Using Sentinel Hub credentials from .env
🛰️ Real-Time Mode: Fetching live Sentinel-2 satellite imagery...
✅ Retrieved satellite images
✓ Detected changes from real imagery
```

---

## 🚀 **Recommended Workflow:**

1. **Start with Synthetic** - Test all features, UI, alerts
2. **Switch to Real-Time** - When ready for actual monitoring
3. **Use Both** - Synthetic for demos, Real-Time for operations

---

**Created:** October 27, 2025
**Feature:** Data Source Toggle (Synthetic ↔ Real-Time)
**Status:** ✅ Fully Functional
