@echo off
REM DeepSafe Frontend - Development Server

echo ========================================
echo   DeepSafe Frontend - Dev Server
echo ========================================
echo.

cd /d "%~dp0frontend"

if not exist "node_modules" (
    echo [ERROR] Dependencies not installed!
    echo.
    echo Please run: install_frontend.bat
    echo.
    pause
    exit /b 1
)

echo [INFO] Starting Next.js development server...
echo.
echo ========================================
echo   Frontend: http://localhost:3000
echo   Backend:  http://localhost:5000
echo ========================================
echo.
echo Make sure your Flask backend is running!
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

call npm run dev

if errorlevel 1 (
    echo.
    echo [ERROR] Failed to start dev server!
    pause
)
