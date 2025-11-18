# 🎯 DeepSafe - Clone and Run Guide

**For people cloning this repository** - Quick start guide to get it running.

---

## 🚀 Quick Start (Complete Beginner)

### 1️⃣ Install Prerequisites (First Time Only)

Download and install these:

- **Anaconda**: https://www.anaconda.com/download  
  (Python environment manager)

- **Node.js**: https://nodejs.org/  
  (JavaScript runtime, get version 18+)

- **NVIDIA Drivers** (if you have NVIDIA GPU):  
  https://www.nvidia.com/download/index.aspx

### 2️⃣ Clone This Repository

```bash
git clone https://github.com/YOUR_USERNAME/DeepSafe.git
cd DeepSafe
```

### 3️⃣ Check If You're Ready

```powershell
.\check_requirements.ps1
```

Should show ✅ for Conda, Node.js, npm.

### 4️⃣ Run Setup (Takes 15 minutes)

```powershell
# Setup all Python environments
.\setup_all.bat

# Install frontend dependencies
cd frontend
npm install
cd ..

# Setup environment file
copy frontend\.env.local.example frontend\.env.local

# Initialize database
python init_database.py
```

### 5️⃣ Start the App

```powershell
# Terminal 1: Start backend
.\start_web_ui.bat

# Terminal 2: Start frontend (open new terminal)
.\start_frontend.bat
```

### 6️⃣ Open in Browser

Go to: **http://localhost:3000**

**Done!** 🎉

---

## ⚠️ Important: External Code

This project uses external protection libraries that need to be cloned separately:

```powershell
# Create folder
mkdir external_repos

# Clone Fawkes (face protection)
git clone https://github.com/Shawn-Shan/fawkes.git external_repos/fawkes

# Clone PhotoGuard (editing protection)
git clone https://github.com/MadryLab/photoguard.git external_repos/photoguard
```

**Why?** These are large separate projects. We integrate them but don't include the code.

---

## 📚 Need More Help?

- **Complete installation**: See `INSTALL.md`
- **Daily usage commands**: See `STARTUP_GUIDE.md`
- **Full documentation**: See `README.md`
- **Problems?**: See "Troubleshooting" in `INSTALL.md`

---

## ✅ Installation Checklist

After running setup, verify:

- [ ] Three conda environments exist: `fawkes`, `mist`, `photoguard`
- [ ] Frontend has `node_modules/` folder
- [ ] Frontend has `.env.local` file
- [ ] External repos cloned: `external_repos/fawkes/`, `external_repos/photoguard/`
- [ ] `ownership_database.json` exists (empty file)
- [ ] Backend starts on port 5000
- [ ] Frontend starts on port 3000
- [ ] Can access http://localhost:3000 in browser

**All checked?** You're ready to protect images! 🛡️

---

## 🎬 First Time Using?

1. **Upload page**: http://localhost:3000/upload
2. Choose an image
3. Select protection layers (keep all enabled)
4. Click "Protect Image"
5. Wait ~2-3 minutes
6. View results!

---

## 💡 Tips

- **First run is slowest** (models download automatically)
- **GPU makes it faster** (but works without)
- **Keep both terminals running** (backend + frontend)
- **Use sample images first** (don't use personal photos until you understand it)

---

**Time Needed:**
- Setup: 15-20 minutes (one time)
- Per image protection: 2-3 minutes
- Reading docs: 10 minutes

**Total to first protected image: ~30 minutes** ⏱️

---

**Quick Commands Reference:**

```powershell
# Check system
.\check_requirements.ps1

# Setup everything
.\setup_all.bat

# Start backend
.\start_web_ui.bat

# Start frontend
.\start_frontend.bat

# Check environments
conda env list

# Test protection
conda activate fawkes
python pipeline\run_fawkes.py test.jpg output\protected.jpg
```

---

**Created:** November 18, 2025  
**For:** First-time users cloning DeepSafe
