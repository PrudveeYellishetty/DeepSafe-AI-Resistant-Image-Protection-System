@echo off
echo ========================================
echo DeepSafe - Restart Flask Backend
echo ========================================
echo.
echo This will restart the Flask backend with CORS support.
echo Make sure you've stopped the old Flask process first!
echo.
echo Starting Flask on http://localhost:5000...
echo.

python web_ui/app.py
