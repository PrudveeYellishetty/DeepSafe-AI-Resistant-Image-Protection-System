@echo off
REM Quick API Test - Tests if API is working

echo.
echo ========================================
echo   Testing DeepSafe API
echo ========================================
echo.

REM Check if server is running
echo [1/3] Checking if API server is running...
curl -s http://localhost:8000/api/status >nul 2>&1
if errorlevel 1 (
    echo [ERROR] API server is not running!
    echo.
    echo Please start the server first:
    echo   start_api.bat
    echo.
    pause
    exit /b 1
)
echo [OK] API server is running!
echo.

REM Get status
echo [2/3] Getting server status...
curl -s http://localhost:8000/api/status
echo.
echo.

REM Check endpoints
echo [3/3] Available endpoints:
curl -s http://localhost:8000
echo.
echo.

echo ========================================
echo   API is working correctly!
echo ========================================
echo.
echo Next steps:
echo   1. Open api/frontend.html in your browser
echo   2. Or use the API endpoints in your app
echo   3. See API_CLI_GUIDE.md for examples
echo.
pause
