@echo off
REM DeepSafe API Server Startup Script

title DeepSafe Protection API

echo.
echo ========================================
echo   🛡️  DeepSafe Protection API Server
echo ========================================
echo.

REM Check if FastAPI is installed
python -c "import fastapi" 2>nul
if errorlevel 1 (
    echo [INFO] FastAPI not found. Installing dependencies...
    echo.
    pip install fastapi uvicorn[standard] python-multipart pydantic
    if errorlevel 1 (
        echo.
        echo [ERROR] Failed to install dependencies!
        echo Please run manually: pip install fastapi uvicorn python-multipart pydantic
        echo.
        pause
        exit /b 1
    )
    echo.
    echo [SUCCESS] Dependencies installed!
    echo.
)

echo [INFO] Starting API server...
echo.
echo ========================================
echo   Server will start on:
echo   - http://localhost:8000
echo.
echo   API Documentation:
echo   - http://localhost:8000/docs
echo.
echo   Web Interface:
echo   - Open api/frontend.html in browser
echo.
echo   Press Ctrl+C to stop the server
echo ========================================
echo.

python api\protection_api.py

if errorlevel 1 (
    echo.
    echo ========================================
    echo [ERROR] API server failed to start!
    echo ========================================
    echo.
    echo Check the error messages above.
    echo Common issues:
    echo   - Port 8000 already in use
    echo   - Missing dependencies
    echo   - Python not in PATH
    echo.
    pause
)

