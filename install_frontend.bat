@echo off
REM DeepSafe Frontend - Quick Start Script

echo ========================================
echo   DeepSafe Frontend - Installation
echo ========================================
echo.

cd /d "%~dp0"

REM Check if Node.js is installed
where node >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Node.js is not installed!
    echo.
    echo Please install Node.js from: https://nodejs.org/
    echo Recommended version: Node.js 18 LTS or higher
    echo.
    pause
    exit /b 1
)

REM Check if npm is installed
where npm >nul 2>&1
if errorlevel 1 (
    echo [ERROR] npm is not installed!
    echo.
    pause
    exit /b 1
)

echo [INFO] Node.js and npm found!
echo.

REM Navigate to frontend directory
if exist "frontend" (
    cd frontend
) else (
    echo [ERROR] frontend directory not found!
    pause
    exit /b 1
)

echo [INFO] Installing dependencies...
echo This may take a few minutes...
echo.

call npm install

if errorlevel 1 (
    echo.
    echo [ERROR] Installation failed!
    pause
    exit /b 1
)

echo.
echo [INFO] Installing additional required packages...
echo.

call npm install tailwindcss-animate

echo.
echo ========================================
echo   Installation Complete!
echo ========================================
echo.
echo Next steps:
echo   1. Start the backend: python web_ui\app.py
echo   2. Start the frontend: npm run dev
echo   3. Open browser: http://localhost:3000
echo.
echo ========================================
echo.

pause
