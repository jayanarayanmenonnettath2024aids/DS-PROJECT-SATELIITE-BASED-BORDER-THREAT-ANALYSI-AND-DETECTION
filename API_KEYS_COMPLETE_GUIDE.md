# 🔑 COMPLETE API KEYS LIST - ALL FREE!

## ⚡ QUICK ANSWER: YOU DON'T NEED ANY API KEYS TO START!

**The code works 100% WITHOUT any API keys using free sample data.**

But here's how to get them if you want better data later:

---

## 1. 🌍 COPERNICUS DATA SPACE (Sentinel-2 Satellite Data)

### What it's for:
Download real Sentinel-2 satellite imagery for your custom area

### Cost:
**100% FREE** - Unlimited downloads

### How to get it:

#### Step 1: Register
1. Go to: **https://dataspace.copernicus.eu/**
2. Click **"Register"** (top right corner)
3. Fill in:
   - Email address
   - Password
   - First name
   - Last name
   - Country
4. Agree to terms
5. Click **"Register"**

#### Step 2: Verify Email
1. Check your email inbox
2. Click verification link
3. Account is activated!

#### Step 3: Login & Get Credentials
1. Login at: https://dataspace.copernicus.eu/
2. Your credentials are:
   - **Username:** Your email address
   - **Password:** Password you set

#### Step 4: Use in Code
Create `.env` file in project root:
```
SENTINEL_USER=your_email@example.com
SENTINEL_PASSWORD=your_password_here
```

Or set environment variables:
```powershell
$env:SENTINEL_USER = "your_email@example.com"
$env:SENTINEL_PASSWORD = "your_password"
```

### Time to get:
**5 minutes** (instant approval)

### When to use:
When you want to download satellite imagery for your specific border area (AOI)

---

## 2. 🛰️ GOOGLE EARTH ENGINE (Cloud Satellite Processing)

### What it's for:
Process massive amounts of satellite data in the cloud (BEST option for large areas)

### Cost:
**100% FREE** for non-commercial/research use

### How to get it:

#### Step 1: Register
1. Go to: **https://earthengine.google.com/signup/**
2. Click **"Sign up"**
3. Login with Google account
4. Fill in project details:
   - **Project type:** Choose "Educational/Research"
   - **Organization:** Your university/school name
   - **Project description:** "Satellite-based border monitoring research project"
   - **Country:** Your country

#### Step 2: Wait for Approval
- Usually takes **1-2 days**
- You'll get email when approved
- For students: Usually auto-approved

#### Step 3: Authenticate
```powershell
pip install earthengine-api
earthengine authenticate
```

This opens browser to login - follow instructions

#### Step 4: Test
```python
import ee
ee.Initialize()
print("Earth Engine ready!")
```

### Time to get:
**1-2 days** (waiting for approval)

### When to use:
- Processing large areas
- Historical data analysis
- Cloud-free composite images
- Advanced analysis in cloud

---

## 3. 🤗 HUGGING FACE (Pre-trained Models & Datasets)

### What it's for:
Download pre-trained AI models and public datasets

### Cost:
**100% FREE** (no limits for public datasets)

### How to get it:

#### Step 1: Register
1. Go to: **https://huggingface.co/join**
2. Fill in:
   - Email
   - Username
   - Password
3. Click **"Sign up"**
4. Verify email

#### Step 2: Create Access Token
1. Login to Hugging Face
2. Click your profile (top right)
3. Go to: **Settings** → **Access Tokens**
4. Click **"New token"**
5. Give it a name: "satellite-project"
6. Role: **"Read"**
7. Click **"Generate token"**
8. **COPY THE TOKEN** (you won't see it again!)

#### Step 3: Use in Code
Create `.env` file:
```
HF_TOKEN=hf_xxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

Or set environment variable:
```powershell
$env:HF_TOKEN = "hf_xxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
```

### Time to get:
**2 minutes** (instant)

### When to use:
- Download public datasets
- Access pre-trained YOLO models
- Share your models

### Note:
Most PUBLIC datasets don't need a token! Token only needed for private datasets or uploading.

---

## 4. 🎯 ROBOFLOW (Dataset Management & Hosting)

### What it's for:
Upload, manage, and version control your training datasets

### Cost:
**FREE TIER:** 10,000 images, 3 projects

### How to get it:

#### Step 1: Register
1. Go to: **https://roboflow.com/**
2. Click **"Get Started Free"**
3. Sign up with:
   - Email
   - Google account
   - Or GitHub account

#### Step 2: Create Workspace
1. Choose workspace name
2. Select **"Public"** (free) or **"Private"** (paid)
3. For free: Choose **"Public"**

#### Step 3: Get API Key
1. Click workspace name (top left)
2. Go to: **Settings** → **Roboflow API**
3. Copy your **Private API Key**

#### Step 4: Use in Code
Create `.env` file:
```
ROBOFLOW_API_KEY=your_key_here
```

### Time to get:
**3 minutes** (instant)

### When to use:
- Hosting training datasets
- Dataset versioning
- Collaboration with team
- Export in different formats (YOLO, COCO, etc.)

---

## 5. 🗺️ MAPBOX (Better Maps for Dashboard) - OPTIONAL

### What it's for:
Better looking maps in Streamlit dashboard (optional - Folium works fine without it)

### Cost:
**FREE TIER:** 50,000 map loads/month

### How to get it:

#### Step 1: Register
1. Go to: **https://account.mapbox.com/auth/signup/**
2. Fill in details
3. Verify email

#### Step 2: Get Token
1. Go to: **https://account.mapbox.com/**
2. Copy your **Default public token**

#### Step 3: Use in Code
```python
# In src/dashboard/app.py
import folium
m = folium.Map(
    location=[27.0, 75.0],
    tiles='https://api.mapbox.com/styles/v1/mapbox/satellite-v9/tiles/{z}/{x}/{y}?access_token=YOUR_TOKEN',
    attr='Mapbox'
)
```

### Time to get:
**3 minutes**

### When to use:
If you want satellite basemap in dashboard (purely cosmetic)

---

## 📋 SUMMARY TABLE

| Service | Free? | Time | Instant? | Required? | Priority |
|---------|-------|------|----------|-----------|----------|
| **Copernicus** | ✅ Yes | 5 min | ✅ Yes | ❌ No | ⭐⭐⭐ Later |
| **Google Earth Engine** | ✅ Yes | 1-2 days | ❌ No | ❌ No | ⭐⭐⭐ Later |
| **Hugging Face** | ✅ Yes | 2 min | ✅ Yes | ❌ No | ⭐⭐ Optional |
| **Roboflow** | ✅ Free tier | 3 min | ✅ Yes | ❌ No | ⭐ Optional |
| **Mapbox** | ✅ Free tier | 3 min | ✅ Yes | ❌ No | ⭐ Optional |

---

## 🎯 MY RECOMMENDATION FOR TODAY:

### PHASE 1: Get Code Working (TODAY)
**Required: NOTHING! Zero API keys!**

```powershell
# Install packages
.\setup.ps1

# Download FREE sample data (no API keys!)
python src/data/download_sentinel.py  # Choose option 1
python src/data/download_sample_dataset.py  # Choose option 1

# Test & run
python test_system.py
streamlit run src/dashboard/app.py
```

### PHASE 2: Better Data (LATER)
**Get these when you have time:**

1. **Copernicus** (5 min) - For real satellite data
2. **Hugging Face** (2 min) - For better datasets

### PHASE 3: Advanced Features (OPTIONAL)
**Only if you need them:**

3. **Google Earth Engine** (1-2 days wait) - For large-scale processing
4. **Roboflow** - For dataset management
5. **Mapbox** - For prettier maps

---

## 🔐 STORING API KEYS SECURELY

### Method 1: `.env` File (RECOMMENDED)

Create `.env` in project root:
```
# Sentinel-2 Data
SENTINEL_USER=your_email@example.com
SENTINEL_PASSWORD=your_password

# Hugging Face
HF_TOKEN=hf_xxxxxxxxxxxxxxxxxxxxx

# Roboflow
ROBOFLOW_API_KEY=your_key_here

# Mapbox (optional)
MAPBOX_TOKEN=pk.xxxxxxxxxxxxxxxxxxxxx
```

Then in code:
```python
from dotenv import load_dotenv
import os

load_dotenv()
user = os.getenv('SENTINEL_USER')
password = os.getenv('SENTINEL_PASSWORD')
```

### Method 2: Environment Variables

**PowerShell:**
```powershell
$env:SENTINEL_USER = "your_email"
$env:SENTINEL_PASSWORD = "your_password"
```

**Permanently (PowerShell):**
```powershell
[Environment]::SetEnvironmentVariable("SENTINEL_USER", "your_email", "User")
[Environment]::SetEnvironmentVariable("SENTINEL_PASSWORD", "your_password", "User")
```

---

## ⚠️ SECURITY TIPS:

1. **NEVER commit `.env` to git!**
   - Already in `.gitignore`
   
2. **Don't hardcode API keys** in source code
   
3. **Use environment variables** or `.env` file

4. **For Hugging Face tokens:**
   - Use "Read" role, not "Write"
   - Regenerate if exposed

5. **For GitHub:**
   - Don't push `.env` file
   - Use GitHub Secrets for CI/CD

---

## 🆘 WHAT IF I CAN'T GET AN API KEY?

### No problem! Here are alternatives:

**Can't get Copernicus:**
- ✅ Use sample data (included)
- ✅ Download manually from: https://dataspace.copernicus.eu/browser/
- ✅ Use Google Earth Engine instead (when approved)
- ✅ Use Landsat (NASA EARTHDATA)

**Can't get Google Earth Engine:**
- ✅ Use Copernicus API
- ✅ Download tiles manually
- ✅ Use sample data

**Can't get Hugging Face:**
- ✅ Most PUBLIC datasets don't need token
- ✅ Download datasets directly from websites
- ✅ Use sample data generator

**Can't get Roboflow:**
- ✅ Not needed! Optional only
- ✅ Manage datasets locally
- ✅ Use standard COCO/YOLO format

---

## 📞 NEED HELP GETTING AN API KEY?

Tell me which one you're stuck on:

1. "Can't register for Copernicus" → I'll help!
2. "Waiting for GEE approval" → Normal, 1-2 days
3. "HuggingFace token not working" → Check format: `hf_...`
4. "Roboflow API key where?" → Settings → Roboflow API

---

## ✅ CHECKLIST - What You Actually Need:

### For TODAY (getting code working):
- [ ] **NOTHING!** Code works without any APIs

### For TOMORROW (better data):
- [ ] Copernicus account (5 min to register)
- [ ] Hugging Face account (2 min to register)

### For NEXT WEEK (advanced features):
- [ ] Google Earth Engine (register today, wait 1-2 days)

### Optional:
- [ ] Roboflow (only if you want dataset hosting)
- [ ] Mapbox (only for prettier maps)

---

## 🚀 ACTION PLAN:

```
TODAY:
└─ Run code with sample data (NO API KEYS!)

TONIGHT (if you have 5 mins):
├─ Register Copernicus
└─ Register Hugging Face

TOMORROW:
└─ Register Google Earth Engine (then wait)

LATER:
└─ Use real API keys when you need custom data
```

---

**The bottom line:** 

# 🎉 YOU DON'T NEED ANY API KEYS TO GET STARTED TODAY!

Just run:
```powershell
.\setup.ps1
python src/data/download_sentinel.py
streamlit run src/dashboard/app.py
```

That's it! 🚀
