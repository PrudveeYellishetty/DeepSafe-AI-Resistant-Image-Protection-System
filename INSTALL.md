# 📦 DeepSafe - Installation Guide

**Simple step-by-step instructions** to get DeepSafe running after cloning.

---

## ⚡ Quick Install (5 Commands)

```powershell
# 1. Check prerequisites
.\check_requirements.ps1

# 2. Setup Python environments
.\setup_all.bat

# 3. Install frontend dependencies
cd frontend
npm install
cd ..

# 4. Setup environment file
copy frontend\.env.local.example frontend\.env.local

# 5. Start the application
.\start_web_ui.bat      # Terminal 1: Backend
.\start_frontend.bat    # Terminal 2: Frontend
```

**Done!** Open http://localhost:3000

---

## 📋 Prerequisites

Before installing, you need:

| Requirement | Download Link | Version |
|-------------|---------------|---------|
| **Windows** | Pre-installed | 10 or 11 |
| **Conda** | https://www.anaconda.com/download | Latest |
| **Node.js** | https://nodejs.org/ | 18+ |
| **NVIDIA GPU** | Check Device Manager | RTX 3050+ |
| **CUDA** | https://developer.nvidia.com/cuda-downloads | 11.8+ |

### Verify Prerequisites

```powershell
# Run requirements checker
.\check_requirements.ps1
```

Should show ✅ for: Conda, Node.js, npm  
Optional ⚠️: GPU, CUDA (for faster processing)

---

## 🔧 Detailed Installation Steps

### Step 1: Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/DeepSafe.git
cd DeepSafe
```

### Step 2: Setup External Repositories

DeepSafe uses external protection libraries. Choose one method:

#### Option A: Git Submodules (If Configured)

```bash
git submodule update --init --recursive
```

#### Option B: Manual Clone (If Submodules Not Set Up)

```powershell
# Create external_repos folder if it doesn't exist
mkdir external_repos -ErrorAction SilentlyContinue

# Clone Fawkes
cd external_repos
git clone https://github.com/Shawn-Shan/fawkes.git
cd ..

# Clone PhotoGuard  
cd external_repos
git clone https://github.com/MadryLab/photoguard.git
cd ..

# Clone Mist-v2 (optional, for advanced protection)
cd external_repos
git clone https://github.com/mist-project/mist-v2.git
cd ..
```

### Step 3: Create Conda Environments

This creates 3 isolated Python environments to avoid dependency conflicts.

```powershell
# Automated setup (recommended)
.\setup_all.bat

# This will:
# - Create fawkes environment (Python 3.8)
# - Create mist environment (Python 3.9)
# - Create photoguard environment (Python 3.10)
# - Install all dependencies
# - Takes 10-15 minutes
```

**Manual setup** (if script fails):

```powershell
# Environment 1: Fawkes
conda create -n fawkes python=3.8 -y
conda activate fawkes
pip install -r environments\requirements_fawkes.txt
conda deactivate

# Environment 2: Mist
conda create -n mist python=3.9 -y
conda activate mist
pip install -r environments\requirements_mist.txt
conda deactivate

# Environment 3: PhotoGuard
conda create -n photoguard python=3.10 -y
conda activate photoguard
pip install -r environments\requirements_photoguard.txt
cd external_repos\photoguard
pip install -e .
cd ..\..
conda deactivate
```

### Step 4: Install Frontend Dependencies

```powershell
cd frontend
npm install
cd ..
```

This installs Next.js and all React dependencies (~700MB, takes 2-5 minutes).

### Step 5: Configure Environment Variables

```powershell
# Copy example environment file
copy frontend\.env.local.example frontend\.env.local

# Edit if needed (optional)
# Default backend URL is http://localhost:5000
```

### Step 6: Verify Installation

```powershell
# Check all environments created
conda env list

# Should show: fawkes, mist, photoguard

# Check GPU availability (optional)
conda activate photoguard
python -c "import torch; print(f'CUDA: {torch.cuda.is_available()}')"
conda deactivate
```

### Step 7: Initialize Database

```powershell
# Create empty ownership database
python -c "import json; open('ownership_database.json', 'w').write('{}');"
```

---

## 🚀 Running the Application

### Start Backend (Flask Server)

```powershell
# Terminal 1
.\start_web_ui.bat

# Should show:
# * Running on http://localhost:5000
```

### Start Frontend (Next.js)

```powershell
# Terminal 2 (new terminal)
.\start_frontend.bat

# Should show:
# - ready started server on 0.0.0.0:3000
```

### Access Application

Open browser: **http://localhost:3000**

---

## ✅ Verification Test

Try protecting a sample image:

```powershell
# Put a test image in the project folder (e.g., test.jpg)

# Activate Fawkes environment
conda activate fawkes

# Protect with Fawkes
python pipeline\run_fawkes.py test.jpg output\test_protected.jpg

# Check output folder
dir output\
```

If you see `test_protected.jpg` - **installation successful!** ✅

---

## 🔧 Troubleshooting

### "Conda command not found"

```powershell
# Add Conda to PATH
# OR restart PowerShell after Conda installation
# OR use Anaconda Prompt instead of PowerShell
```

### "npm command not found"

```powershell
# Install Node.js from https://nodejs.org/
# Restart terminal after installation
```

### "CUDA not available" (GPU not detected)

**CPU Mode:**
- Everything still works, just slower
- Fawkes: 40s (same speed)
- PhotoGuard: 20-30 minutes (vs 2-3 min with GPU)

**Fix GPU:**
```powershell
# Install NVIDIA drivers
# Install CUDA Toolkit 11.8+
# Verify: nvidia-smi
```

### "Port 3000 already in use"

```powershell
# Kill process on port 3000
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Or change frontend port
cd frontend
# Edit package.json: "dev": "next dev -p 3001"
npm run dev
```

### "Port 5000 already in use"

```powershell
# Kill process on port 5000
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### "External repos not found"

```powershell
# Clone manually (see Step 2 above)
# Or check if Git submodules configured:
git submodule update --init --recursive
```

---

## 📁 Folder Structure After Installation

```
DeepSafe/
├── frontend/
│   ├── node_modules/        ✅ (after npm install)
│   └── .env.local           ✅ (after copying example)
├── external_repos/
│   ├── fawkes/              ✅ (after cloning)
│   ├── photoguard/          ✅ (after cloning)
│   └── mist-v2/             ✅ (optional)
├── output/                  ✅ (for protected images)
├── temp/                    ✅ (for temporary files)
├── web_ui/
│   ├── uploads/             ✅ (for user uploads)
│   └── protected/           ✅ (for processed images)
└── ownership_database.json  ✅ (after init)
```

---

## 🎯 Next Steps

After successful installation:

1. **Read the docs:**
   - `README.md` - Full documentation
   - `STARTUP_GUIDE.md` - Daily usage commands
   - `QUICK_START.md` - Quick reference

2. **Try the demo:**
   - Upload an image at http://localhost:3000/upload
   - Select protection layers
   - Wait for processing
   - View results

3. **Test all modules:**
   - See `STARTUP_GUIDE.md` for testing commands
   - Check `verification/` folder for tests

---

## 📞 Still Having Issues?

1. **Check requirements:** `.\check_requirements.ps1`
2. **Review logs:** Look at terminal output for errors
3. **Check documentation:** `README.md`, `STARTUP_GUIDE.md`
4. **Create issue:** GitHub Issues with error details

---

## ⏱️ Installation Time Estimate

| Step | Time |
|------|------|
| Clone repo | 1-2 min |
| Clone external repos | 2-3 min |
| Setup conda environments | 10-15 min |
| Install frontend deps | 2-5 min |
| Configure & verify | 2 min |
| **Total** | **~20-30 minutes** |

---

**Last Updated:** November 18, 2025  
**Status:** Ready for installation ✅
