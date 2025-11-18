# 🚀 DeepSafe - Complete Startup Guide

This guide contains **every command needed** to run DeepSafe from scratch after booting your laptop.

---

## 📋 Table of Contents

1. [System Requirements](#system-requirements)
2. [First Time Setup (One-Time)](#first-time-setup-one-time)
3. [Daily Startup Commands](#daily-startup-commands)
4. [Using the Application](#using-the-application)
5. [Stopping the Application](#stopping-the-application)
6. [Troubleshooting](#troubleshooting)

---

## 💻 System Requirements

Before starting, ensure you have:

- ✅ **Windows 10/11**
- ✅ **Anaconda or Miniconda** installed
- ✅ **Node.js 18+** installed
- ✅ **NVIDIA GPU** (recommended, RTX 3050 or better)
- ✅ **CUDA 11.8+** installed
- ✅ **8GB+ RAM**

---

## 🔧 First Time Setup (One-Time)

Run these commands **only once** when setting up the project for the first time.

### Step 1: Navigate to Project Directory

```powershell
cd C:\Users\varik\OneDrive\Desktop\DeefSafe_conda
```

### Step 2: Create Conda Environments

DeepSafe uses **multiple isolated Python environments** to avoid dependency conflicts.

#### Environment 1: Fawkes (Python 3.8)

```powershell
conda create -n fawkes python=3.8 -y
conda activate fawkes
pip install tensorflow==2.4.1 keras==2.4.3 numpy==1.19.5 mtcnn fawkes
conda deactivate
```

#### Environment 2: Mist (Python 3.9)

```powershell
conda create -n mist python=3.9 -y
conda activate mist
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
# Add mist-specific dependencies here
conda deactivate
```

#### Environment 3: PhotoGuard (Python 3.10)

```powershell
conda create -n photoguard python=3.10 -y
conda activate photoguard
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121
cd external_repos\photoguard
pip install -e .
cd ..\..
conda deactivate
```

### Step 3: Install Frontend Dependencies

```powershell
cd frontend
npm install
cd ..
```

### Step 4: Verify Installation

```powershell
# Check conda environments
conda env list

# Should show: fawkes, mist, photoguard

# Check GPU availability
conda activate photoguard
python -c "import torch; print(f'CUDA Available: {torch.cuda.is_available()}')"
conda deactivate

# Check Node.js
node --version
npm --version
```

---

## ⚡ Daily Startup Commands

Run these commands **every time** you boot your laptop and want to use DeepSafe.

### Option 1: Using PowerShell (Recommended)

Open **PowerShell** and run the following commands:

#### Step 1: Navigate to Project Directory

```powershell
cd C:\Users\varik\OneDrive\Desktop\DeefSafe_conda
```

#### Step 2: Start Backend Server (Flask on Port 5000)

```powershell
# Open a NEW PowerShell window (or tab) and run:
cd C:\Users\varik\OneDrive\Desktop\DeefSafe_conda
python web_ui\app.py
```

**Expected Output:**
```
======================================================================
DeepSafe Web Interface Starting...
======================================================================
Upload folder: C:\Users\varik\OneDrive\Desktop\DeefSafe_conda\web_ui\uploads
Output folder: C:\Users\varik\OneDrive\Desktop\DeefSafe_conda\web_ui\protected
======================================================================

🌐 Starting server on http://localhost:5000
Press Ctrl+C to stop

 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

✅ **Backend is now running!** Keep this window open.

#### Step 3: Start Frontend Server (Next.js on Port 3001)

```powershell
# Open ANOTHER PowerShell window and run:
cd C:\Users\varik\OneDrive\Desktop\DeefSafe_conda\frontend
npm run dev
```

**Expected Output:**
```
> deepsafe-frontend@1.0.0 dev
> next dev

 ⚠ Port 3000 is in use, trying 3001 instead.
  ▲ Next.js 14.2.33
  - Local:        http://localhost:3001

 ✓ Ready in 2.3s
```

✅ **Frontend is now running!** Keep this window open.

#### Step 4: Open Application in Browser

Open your browser and navigate to:

```
http://localhost:3001
```

🎉 **DeepSafe is now fully running!**

---

### Option 2: Using Batch Files (Quick Start)

Create these batch files for even faster startup:

#### Create `start_backend.bat`:

```batch
@echo off
cd C:\Users\varik\OneDrive\Desktop\DeefSafe_conda
echo Starting DeepSafe Backend...
python web_ui\app.py
pause
```

#### Create `start_frontend.bat`:

```batch
@echo off
cd C:\Users\varik\OneDrive\Desktop\DeefSafe_conda\frontend
echo Starting DeepSafe Frontend...
npm run dev
pause
```

#### Create `start_deepsafe.bat` (Starts Both):

```batch
@echo off
echo ===================================
echo   Starting DeepSafe Application
echo ===================================
echo.
echo Starting Backend Server...
start cmd /k "cd C:\Users\varik\OneDrive\Desktop\DeefSafe_conda && python web_ui\app.py"
timeout /t 3 /nobreak >nul

echo Starting Frontend Server...
start cmd /k "cd C:\Users\varik\OneDrive\Desktop\DeefSafe_conda\frontend && npm run dev"
timeout /t 5 /nobreak >nul

echo.
echo ===================================
echo   DeepSafe is starting up!
echo ===================================
echo.
echo Backend:  http://localhost:5000
echo Frontend: http://localhost:3001
echo.
echo Opening browser...
timeout /t 3 /nobreak >nul
start http://localhost:3001
echo.
echo Press any key to exit (servers will keep running)...
pause >nul
```

**To use:** Just double-click `start_deepsafe.bat` from Windows Explorer!

---

## 📱 Using the Application

### 1. Upload Page

Navigate to: `http://localhost:3001/upload`

1. **Drag and drop** an image or click to browse
2. **Enter owner name** (required)
3. **Select protection layers:**
   - ✅ Fawkes Cloaking (identity protection)
   - ✅ PhotoGuard Shield (anti-editing)
   - ✅ Invisible Watermark (ownership)
   - ✅ C2PA Provenance (cryptographic proof)
4. **Configure advanced options** (optional):
   - Fawkes Mode: Low/Mid/High
   - PhotoGuard Mode: Low/High
   - Watermark Strength: 1-30
5. Click **"Protect Image"**

### 2. Processing Page

Automatically redirected to: `http://localhost:3001/processing/[jobId]`

- Watch real-time progress through 4 stages:
  1. 🎭 Fawkes Cloaking (0-30%)
  2. 🛡️ PhotoGuard Shield (30-75%)
  3. 💧 Invisible Watermark (75-100%)
  4. 📋 C2PA Provenance (100%)
- View PSNR quality metrics
- See processing time
- Auto-redirects to results when complete

### 3. Result Page

Automatically redirected to: `http://localhost:3001/result/[jobId]`

- **Before/After comparison** with interactive slider
- **Download protected image** button
- **View detailed analysis** (heatmaps, metrics)
- **Verify protection layers** (verification page)
- **Metadata viewer** (JSON format)

### 4. Analysis Page

Navigate to: `http://localhost:3001/analyze/[jobId]`

- **Fawkes Tab:** Perturbation heatmaps
- **PhotoGuard Tab:** Difference maps
- **Watermark Tab:** Robustness tests
- **C2PA Tab:** Cryptographic metadata
- View detailed metrics for each layer

### 5. Verify Page

Navigate to: `http://localhost:3001/verify`

- Upload protected image
- View all embedded protections
- Verify authenticity
- Check C2PA signatures
- Extract watermark data

---

## 🛑 Stopping the Application

### Method 1: Close Terminal Windows

Simply close the PowerShell/CMD windows running the servers.

### Method 2: Use Ctrl+C

In each terminal window:
1. Press `Ctrl + C`
2. Wait for graceful shutdown
3. Close the window

### Method 3: Kill Processes (If Stuck)

```powershell
# Kill Flask backend
Get-Process -Name python | Where-Object {$_.Path -like "*app.py*"} | Stop-Process -Force

# Kill Next.js frontend
Get-Process -Name node | Where-Object {$_.Path -like "*next*"} | Stop-Process -Force
```

---

## 🔧 Troubleshooting

### Issue 1: Port Already in Use

**Error:** `Port 5000 is already in use` or `Port 3001 is already in use`

**Solution:**

```powershell
# Find and kill process on port 5000 (Backend)
netstat -ano | findstr :5000
taskkill /PID <PID_NUMBER> /F

# Find and kill process on port 3001 (Frontend)
netstat -ano | findstr :3001
taskkill /PID <PID_NUMBER> /F

# Then restart the servers
```

### Issue 2: Backend Returns 404 Errors

**Error:** Dashboard shows "Job not found" or empty content

**Cause:** Backend was restarted and lost job data (stored in memory)

**Solution:**
1. Upload a **new image** (don't use old job IDs)
2. Old job IDs won't work after backend restart
3. For persistence, use a database (future improvement)

### Issue 3: CUDA Not Available

**Error:** `CUDA Available: False`

**Solution:**

```powershell
# Check NVIDIA driver
nvidia-smi

# Reinstall PyTorch with CUDA support
conda activate photoguard
pip uninstall torch torchvision
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121
conda deactivate
```

### Issue 4: Module Not Found Errors

**Error:** `ModuleNotFoundError: No module named 'xxx'`

**Solution:**

```powershell
# Reinstall dependencies
cd C:\Users\varik\OneDrive\Desktop\DeefSafe_conda

# For backend
pip install flask flask-cors werkzeug opencv-python numpy matplotlib

# For frontend
cd frontend
npm install
cd ..
```

### Issue 5: Frontend Shows Blank Page

**Cause:** Backend not running or API connection failed

**Solution:**

1. Check backend is running: `http://localhost:5000`
2. Check browser console for errors (F12)
3. Verify CORS is enabled in Flask
4. Restart both servers

### Issue 6: Image Processing Fails

**Error:** Protection fails during processing

**Solution:**

```powershell
# Check if conda environment is activated
conda env list

# Activate correct environment
conda activate fawkes
# Test Fawkes
python -c "import fawkes; print('OK')"
conda deactivate

conda activate photoguard
# Test PhotoGuard
python -c "import torch; print('OK')"
conda deactivate
```

---

## 📊 System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   Browser (localhost:3001)               │
│  ┌───────────┬────────────┬──────────┬────────────┐    │
│  │  Upload   │ Processing │  Result  │  Analysis  │    │
│  └───────────┴────────────┴──────────┴────────────┘    │
└─────────────────────────────────────────────────────────┘
                         │
                    HTTP Requests
                         │
                         ▼
┌─────────────────────────────────────────────────────────┐
│            Next.js Frontend (Port 3001)                  │
│  - React Components                                      │
│  - Framer Motion Animations                             │
│  - Tailwind CSS Styling                                 │
└─────────────────────────────────────────────────────────┘
                         │
                    API Calls
                         │
                         ▼
┌─────────────────────────────────────────────────────────┐
│            Flask Backend (Port 5000)                     │
│  - REST API Endpoints                                    │
│  - Job Management                                        │
│  - Image Processing                                      │
└─────────────────────────────────────────────────────────┘
                         │
                    Subprocess Calls
                         │
        ┌────────────────┼────────────────┐
        ▼                ▼                ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│ Fawkes Env   │  │PhotoGuard Env│  │ Watermark    │
│ (Python 3.8) │  │ (Python 3.10)│  │ & C2PA       │
│              │  │              │  │              │
│ - TensorFlow │  │ - PyTorch    │  │ - OpenCV     │
│ - MTCNN      │  │ - CUDA       │  │ - JSON       │
└──────────────┘  └──────────────┘  └──────────────┘
```

---

## 🎯 Quick Reference

### Essential URLs

| Service | URL | Purpose |
|---------|-----|---------|
| **Homepage** | http://localhost:3001 | Landing page with features |
| **Upload** | http://localhost:3001/upload | Upload and configure protection |
| **Backend API** | http://localhost:5000 | REST API endpoint |

### Essential Commands

| Task | Command |
|------|---------|
| **Start Backend** | `python web_ui\app.py` |
| **Start Frontend** | `npm run dev` (in frontend folder) |
| **Check Conda Envs** | `conda env list` |
| **Activate Fawkes** | `conda activate fawkes` |
| **Activate PhotoGuard** | `conda activate photoguard` |
| **Check GPU** | `nvidia-smi` |
| **Check CUDA** | `python -c "import torch; print(torch.cuda.is_available())"` |

### Project Structure

```
DeefSafe_conda/
├── frontend/              # Next.js application
│   ├── app/              # Pages (upload, processing, result, etc.)
│   ├── components/       # React components
│   ├── lib/              # API client
│   └── package.json      # Node dependencies
│
├── web_ui/               # Flask backend
│   ├── app.py           # Main server file
│   ├── uploads/         # Uploaded images
│   └── protected/       # Protected images
│
├── orchestrator/         # Protection pipeline
│   └── protection_pipeline.py
│
├── watermark/            # Watermark & C2PA
│   ├── invisible_watermark.py
│   └── c2pa_metadata.py
│
├── external_repos/       # External protection modules
│   ├── fawkes/
│   └── photoguard/
│
└── environments/         # Conda environment configs
```

---

## 📝 Development Notes

### Adding New Features

1. **Frontend changes:** Edit files in `frontend/app/` or `frontend/components/`
2. **Backend changes:** Edit `web_ui/app.py`
3. **Protection logic:** Edit `orchestrator/protection_pipeline.py`

### Hot Reload

- ✅ **Frontend:** Auto-reloads on save (Next.js)
- ✅ **Backend:** Auto-reloads on save (Flask debug mode)

### Environment Variables

Create `frontend/.env.local`:

```env
NEXT_PUBLIC_API_URL=http://localhost:5000
```

---

## 🎓 Learning Resources

- **Next.js:** https://nextjs.org/docs
- **Flask:** https://flask.palletsprojects.com/
- **Fawkes:** https://github.com/Shawn-Shan/fawkes
- **PhotoGuard:** https://github.com/MadryLab/photoguard
- **Framer Motion:** https://www.framer.com/motion/

---

## ✅ Pre-Flight Checklist

Before starting DeepSafe, verify:

- [ ] Conda is installed (`conda --version`)
- [ ] Node.js is installed (`node --version`)
- [ ] All 3 conda environments exist (`conda env list`)
- [ ] CUDA is available (`nvidia-smi`)
- [ ] Project folder exists at `C:\Users\varik\OneDrive\Desktop\DeefSafe_conda`
- [ ] Frontend dependencies installed (`frontend/node_modules` exists)
- [ ] No processes on port 5000 or 3001

---

## 🚀 Complete Startup Sequence (Copy-Paste)

### Terminal 1 (Backend):
```powershell
cd C:\Users\varik\OneDrive\Desktop\DeefSafe_conda
python web_ui\app.py
```

### Terminal 2 (Frontend):
```powershell
cd C:\Users\varik\OneDrive\Desktop\DeefSafe_conda\frontend
npm run dev
```

### Browser:
```
http://localhost:3001
```

---

**Last Updated:** November 17, 2025  
**Version:** 2.0  
**Made with 🛡️ to protect your digital identity**
