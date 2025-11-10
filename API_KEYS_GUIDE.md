# 🔑 FREE API Keys & Setup Guide

This document lists ALL the API keys you need and HOW TO GET THEM (all FREE!).

---

## 🌍 1. Copernicus Data Space (Sentinel-2 Satellite Data) - FREE

**What it's for:** Download Sentinel-2 satellite imagery

**How to get:**
1. Go to: https://dataspace.copernicus.eu/
2. Click "Register" (top right)
3. Fill in your details (use your email)
4. Verify your email
5. Login and you'll get your credentials

**What you need:**
- Username (your email)
- Password (what you set)

**Where to put it:**
```bash
# Windows PowerShell - Set environment variables
$env:SENTINEL_USER = "your_email@example.com"
$env:SENTINEL_PASSWORD = "your_password"
```

Or create a file `.env` in the project root:
```
SENTINEL_USER=your_email@example.com
SENTINEL_PASSWORD=your_password
```

**Cost:** 100% FREE, unlimited downloads

---

## 🛰️ 2. NASA EARTHDATA (Alternative Satellite Source) - FREE

**What it's for:** Alternative to Copernicus, download Landsat/MODIS data

**How to get:**
1. Go to: https://urs.earthdata.nasa.gov/users/new
2. Register with your email
3. Verify email
4. Login to get access

**What you need:**
- Username
- Password

**Where to put it:**
```bash
$env:EARTHDATA_USER = "your_username"
$env:EARTHDATA_PASSWORD = "your_password"
```

**Cost:** 100% FREE

---

## 🗺️ 3. Google Earth Engine (Optional but POWERFUL) - FREE

**What it's for:** Cloud-based satellite data processing (BEST option!)

**How to get:**
1. Go to: https://earthengine.google.com/signup/
2. Sign up with Google account
3. Fill in project information (say "Educational Research")
4. Wait for approval (usually 1-2 days)
5. Once approved, you can use it

**What you need:**
- Google account
- Approval (automatic for students)

**Setup:**
```bash
pip install earthengine-api
earthengine authenticate
```

**Cost:** 100% FREE for non-commercial use

---

## 📊 4. Hugging Face (For Pre-trained Models) - FREE

**What it's for:** Download pre-trained YOLO models and datasets

**How to get:**
1. Go to: https://huggingface.co/join
2. Sign up with email
3. Go to Settings → Access Tokens
4. Create new token

**What you need:**
- API Token

**Where to put it:**
```bash
$env:HF_TOKEN = "hf_xxxxxxxxxxxxxxxxxxxxx"
```

**Cost:** 100% FREE

---

## 🎯 5. Roboflow (Dataset Management) - FREE TIER

**What it's for:** Host and manage training datasets

**How to get:**
1. Go to: https://roboflow.com/
2. Sign up (free tier: 10,000 images)
3. Create workspace
4. Get API key from Settings

**What you need:**
- API Key

**Where to put it:**
```bash
$env:ROBOFLOW_API_KEY = "your_api_key"
```

**Cost:** FREE tier (enough for this project)

---

## 📦 WHAT YOU NEED TO START TODAY:

### MINIMUM (Required):
1. ✅ **Copernicus Data Space** - For satellite data
   - Register at: https://dataspace.copernicus.eu/

### RECOMMENDED (Makes life easier):
2. ✅ **Google Earth Engine** - For easier satellite processing
   - Register at: https://earthengine.google.com/signup/

### OPTIONAL (For better results):
3. ⭐ **Hugging Face** - For datasets
   - Register at: https://huggingface.co/join

---

## 🚀 QUICK SETUP (Copy-Paste):

### Step 1: Create `.env` file in project root

```bash
# In PowerShell, run:
cd c:\Users\JAYAN\Downloads\ds\satellite-intrusion
```

Create file `.env` with this content:
```
# Sentinel Data (REQUIRED)
SENTINEL_USER=your_email@example.com
SENTINEL_PASSWORD=your_password

# Google Earth Engine (OPTIONAL but recommended)
GOOGLE_APPLICATION_CREDENTIALS=path/to/service-account.json

# Hugging Face (OPTIONAL)
HF_TOKEN=hf_xxxxxxxxxxxxxxxxxxxxx

# Roboflow (OPTIONAL)
ROBOFLOW_API_KEY=your_key_here
```

### Step 2: Load environment variables in Python

I'll add code to automatically load these!

---

## ⏱️ TIME TO GET KEYS:

1. Copernicus: **5 minutes** (instant approval)
2. NASA EARTHDATA: **5 minutes** (instant approval)
3. Google Earth Engine: **1-2 days** (needs approval, but worth it!)
4. Hugging Face: **2 minutes** (instant)
5. Roboflow: **3 minutes** (instant)

---

## 🎯 PRIORITY ORDER:

**Do this RIGHT NOW (5 mins):**
1. Register Copernicus Data Space
2. Register Hugging Face

**Do this TODAY (optional but helpful):**
3. Register Google Earth Engine (wait for approval)
4. Register Roboflow if you want to host datasets

---

## ❓ HAVING ISSUES?

### "Copernicus login not working"
- Try new API endpoint: https://identity.dataspace.copernicus.eu/
- Old endpoint might be deprecated

### "Can't download satellite data"
- I'll add code to use FREE sample data from Hugging Face
- No API needed!

### "Google Earth Engine not approved yet"
- Don't worry! We can work with direct downloads
- GEE is optional, just faster

---

## 💡 MY RECOMMENDATION:

**For TODAY (to get working code):**
- Skip all APIs initially
- I'll modify code to use FREE sample datasets from:
  - Hugging Face datasets (no key needed for public datasets)
  - Sample Sentinel tiles from public sources
  - Pre-downloaded UAV datasets

**For PRODUCTION (once you have time):**
- Get Copernicus account (best quality data)
- Get Google Earth Engine (easiest processing)

---

I'll now modify the code to work with **NO API KEYS initially** using free sample data!

Tell me:
1. Do you want to register for Copernicus now (5 mins) or skip for today?
2. Should I make code work with sample data first (zero setup)?

