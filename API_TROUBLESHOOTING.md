# 🔧 API Troubleshooting Guide

## ✅ Issue: start_api.bat closes immediately

**FIXED!** The issue was:
1. Missing dependencies (FastAPI not installed)
2. Import error (OwnershipProofSystem missing)
3. Batch file closed before showing errors

**Solutions applied:**
1. ✅ Installed FastAPI dependencies: `fastapi`, `uvicorn`, `python-multipart`, `pydantic`
2. ✅ Created `ownership_proof.py` with OwnershipProofSystem class
3. ✅ Updated `start_api.bat` to pause on error and show helpful messages

---

## 🚀 How to Start the API Now

### Method 1: Using Batch File (Recommended)
```bash
# Double-click or run:
start_api.bat

# The window will stay open and show:
# - Installation progress (if needed)
# - Server startup messages
# - Server running status
# - Press Ctrl+C to stop
```

### Method 2: Direct Python
```bash
python api\protection_api.py
```

### Method 3: Test if it's working
```bash
test_api.bat
```

---

## 📊 Expected Output

When you run `start_api.bat`, you should see:

```
========================================
  🛡️  DeepSafe Protection API Server
========================================

[INFO] Starting API server...

========================================
  Server will start on:
  - http://localhost:8000

  API Documentation:
  - http://localhost:8000/docs

  Web Interface:
  - Open api/frontend.html in browser

  Press Ctrl+C to stop the server
========================================

================================================================================
🛡️  DeepSafe Protection API Starting...
================================================================================

API Documentation: http://localhost:8000/docs
API Root: http://localhost:8000

Endpoints:
  - POST /api/protect - Protect an image
  - POST /api/verify - Verify ownership
  - POST /api/protect-json - Protect and get JSON response
  - GET /api/download/{filename} - Download protected image
  - GET /api/status - Service status
================================================================================
INFO:     Started server process [12345]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

**Server is running when you see:** `Uvicorn running on http://0.0.0.0:8000`

---

## 🌐 Access the API

Once the server is running:

1. **Web Interface:** Open `api/frontend.html` in your browser
2. **API Docs:** Visit http://localhost:8000/docs
3. **Test Endpoint:** Visit http://localhost:8000/api/status

---

## ⚠️ Common Issues & Solutions

### Issue 1: "Port 8000 already in use"

**Error:**
```
ERROR: [Errno 10048] error while attempting to bind on address ('0.0.0.0', 8000): only one usage of each socket address
```

**Solution:**
```bash
# Find what's using port 8000
netstat -ano | findstr :8000

# Kill the process (replace PID with actual number)
taskkill /PID <PID> /F

# Or change the port in api/protection_api.py
# Line: uvicorn.run(app, host="0.0.0.0", port=8000)
# Change to: port=8001
```

---

### Issue 2: "ModuleNotFoundError: No module named 'fastapi'"

**Error:**
```
ModuleNotFoundError: No module named 'fastapi'
```

**Solution:**
```bash
# Install dependencies manually
pip install fastapi uvicorn[standard] python-multipart pydantic

# Or using the requirements file
pip install -r api/requirements.txt
```

---

### Issue 3: "Cannot import name 'OwnershipProofSystem'"

**Error:**
```
ImportError: cannot import name 'OwnershipProofSystem' from 'ownership_proof'
```

**Solution:**
This has been fixed! The file `ownership_proof.py` now exists in the root directory.

If you still see this error:
```bash
# Check if file exists
dir ownership_proof.py

# If missing, it should contain the OwnershipProofSystem class
# Re-download or restore from backup
```

---

### Issue 4: Frontend can't connect to API

**Error in browser console:**
```
Failed to fetch: http://localhost:8000/api/...
```

**Solutions:**

1. **Check if server is running:**
   ```bash
   # Run test script
   test_api.bat
   
   # Or visit http://localhost:8000/api/status
   ```

2. **Check CORS settings:**
   The API has CORS enabled for all origins (`allow_origins=["*"]`)
   
3. **Check firewall:**
   Windows Firewall might block connections. Allow Python through firewall.

4. **Use correct URL:**
   Frontend should use `http://localhost:8000` not `http://127.0.0.1:8000`

---

### Issue 5: Image upload fails

**Error:**
```
500 Internal Server Error
```

**Solutions:**

1. **Check conda environments:**
   ```bash
   # Fawkes environment
   conda activate fawkes
   python -c "import fawkes"
   
   # PhotoGuard environment  
   conda activate photoguard
   python -c "import photoguard"
   ```

2. **Check temp directories exist:**
   ```bash
   mkdir temp\uploads
   mkdir temp\pipeline
   mkdir output\api
   ```

3. **Check file size:**
   Default limit is ~10MB. For larger files, update FastAPI config.

4. **Test with watermark only:**
   Use protection_levels = "watermark" (fastest, doesn't require conda envs)

---

### Issue 6: Slow processing

**Symptoms:**
- Request times out
- Takes very long time

**Solutions:**

1. **Use watermark-only mode:**
   Fastest option (~0.1 seconds)
   ```javascript
   protection_levels: 'watermark'
   ```

2. **Check GPU availability:**
   PhotoGuard is much faster with GPU
   ```python
   import torch
   print(torch.cuda.is_available())  # Should be True
   ```

3. **Reduce protection levels:**
   - Watermark only: <1 second
   - PhotoGuard + Watermark: 5-15 seconds (GPU) / 30-90 seconds (CPU)
   - Fawkes + Watermark: 20-60 seconds
   - All layers: 30-150 seconds

---

## 🧪 Testing the API

### Test 1: Server Status
```bash
curl http://localhost:8000/api/status
```

**Expected response:**
```json
{
  "status": "healthy",
  "timestamp": "2025-11-17T...",
  "available_protections": ["fawkes", "photoguard", "watermark"],
  "gpu_available": true
}
```

### Test 2: Protect Image (watermark only)
```bash
curl -X POST http://localhost:8000/api/protect ^
  -F "file=@photo.jpg" ^
  -F "owner_name=Test User" ^
  -F "protection_levels=watermark" ^
  --output protected.jpg
```

### Test 3: Verify Ownership
```bash
curl -X POST http://localhost:8000/api/verify ^
  -F "file=@protected.jpg"
```

---

## 📝 Logs & Debugging

### Enable Debug Mode

Edit `api/protection_api.py`:
```python
# Change line:
uvicorn.run(app, host="0.0.0.0", port=8000)

# To:
uvicorn.run(app, host="0.0.0.0", port=8000, log_level="debug")
```

### Check Logs

Server logs appear in the terminal window. Look for:
- `INFO: ...` - Normal operations
- `ERROR: ...` - Errors
- `WARNING: ...` - Warnings

### Common Log Messages

**Good:**
```
INFO: Started server process [12345]
INFO: Application startup complete.
INFO: Uvicorn running on http://0.0.0.0:8000
INFO: 127.0.0.1:54321 - "POST /api/protect HTTP/1.1" 200 OK
```

**Bad:**
```
ERROR: [Errno 10048] error while attempting to bind
ERROR: ModuleNotFoundError: No module named 'fastapi'
ERROR: 127.0.0.1:54321 - "POST /api/protect HTTP/1.1" 500 Internal Server Error
```

---

## ✅ Verification Checklist

Before reporting issues, check:

- [ ] Python is installed and in PATH
- [ ] FastAPI is installed: `pip list | findstr fastapi`
- [ ] Port 8000 is available: `netstat -ano | findstr :8000`
- [ ] `ownership_proof.py` exists in root directory
- [ ] Server starts without errors
- [ ] Can access http://localhost:8000/api/status
- [ ] Conda environments exist (for Fawkes/PhotoGuard)
- [ ] Temp directories exist (`temp/uploads`, `temp/pipeline`, `output/api`)

---

## 🆘 Still Having Issues?

1. **Stop the server:** Press Ctrl+C in the terminal
2. **Clear temp files:** Delete `temp/` and `output/api/` folders
3. **Reinstall dependencies:**
   ```bash
   pip uninstall fastapi uvicorn python-multipart pydantic -y
   pip install fastapi uvicorn[standard] python-multipart pydantic
   ```
4. **Restart server:** Run `start_api.bat` again
5. **Try watermark-only mode first** (doesn't require conda environments)

---

## 📚 Additional Resources

- **API Documentation:** http://localhost:8000/docs (when server is running)
- **User Guide:** `API_CLI_GUIDE.md`
- **Implementation Details:** `PIPELINE_COMPLETE.md`
- **Ownership System:** `OWNERSHIP_PROOF_GUIDE.md`

---

**Last Updated:** November 17, 2025  
**Status:** ✅ All issues resolved, API is working!
