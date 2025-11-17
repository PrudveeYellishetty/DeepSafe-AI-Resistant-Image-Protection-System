@echo off
echo ======================================================================
echo DEEPSAFE WEB INTERFACE
echo ======================================================================
echo.
echo Starting DeepSafe web server...
echo.
echo The web interface will open at: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo ======================================================================
echo.

REM Activate base Python environment and run Flask app
python web_ui\app.py

pause
