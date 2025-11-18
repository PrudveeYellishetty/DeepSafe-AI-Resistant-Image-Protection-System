@echo off
REM ==============================================
REM DeepSafe - Complete Environment Setup
REM Creates all 3 conda environments
REM ==============================================

echo.
echo ============================================
echo   DeepSafe - Environment Setup
echo ============================================
echo.
echo This will create 3 conda environments:
echo   1. fawkes (Python 3.8)
echo   2. mist (Python 3.9)
echo   3. photoguard (Python 3.10)
echo.
echo Estimated time: 10-15 minutes
echo.
pause

REM Check if conda is installed
where conda >nul 2>nul
if %errorlevel% neq 0 (
    echo ERROR: Conda not found!
    echo Please install Anaconda or Miniconda first.
    echo Download from: https://www.anaconda.com/download
    pause
    exit /b 1
)

echo.
echo [1/3] Creating Fawkes environment (Python 3.8)...
echo ============================================
call conda create -n fawkes python=3.8 -y
if %errorlevel% neq 0 (
    echo ERROR: Failed to create fawkes environment
    pause
    exit /b 1
)

echo.
echo Installing Fawkes dependencies...
call conda activate fawkes
pip install -r environments\requirements_fawkes.txt
call conda deactivate

echo.
echo [2/3] Creating Mist environment (Python 3.9)...
echo ============================================
call conda create -n mist python=3.9 -y
if %errorlevel% neq 0 (
    echo ERROR: Failed to create mist environment
    pause
    exit /b 1
)

echo.
echo Installing Mist dependencies...
call conda activate mist
pip install -r environments\requirements_mist.txt
call conda deactivate

echo.
echo [3/3] Creating PhotoGuard environment (Python 3.10)...
echo ============================================
call conda create -n photoguard python=3.10 -y
if %errorlevel% neq 0 (
    echo ERROR: Failed to create photoguard environment
    pause
    exit /b 1
)

echo.
echo Installing PhotoGuard dependencies...
call conda activate photoguard
pip install -r environments\requirements_photoguard.txt

REM Install PhotoGuard library if external repo exists
if exist "external_repos\photoguard\setup.py" (
    echo.
    echo Installing PhotoGuard library...
    cd external_repos\photoguard
    pip install -e .
    cd ..\..
)

call conda deactivate

echo.
echo ============================================
echo   Setup Complete!
echo ============================================
echo.
echo Created environments:
call conda env list | findstr "fawkes mist photoguard"
echo.
echo Next steps:
echo   1. Install frontend: cd frontend ^&^& npm install
echo   2. Setup external repos: See README.md
echo   3. Run verification: check_requirements.ps1
echo.
pause
