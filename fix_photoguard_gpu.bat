@echo off
REM Fix PhotoGuard GPU Support and Protection Strength

echo ╔════════════════════════════════════════════════════════╗
echo ║     FIXING PHOTOGUARD - GPU + PROTECTION STRENGTH     ║
echo ╚════════════════════════════════════════════════════════╝
echo.

echo ISSUE 1: PyTorch CPU-only version detected
echo ISSUE 2: Protection strength too low (1.3%% vs 15%% target)
echo.
echo FIXES:
echo   1. Activate photoguard conda environment
echo   2. Install PyTorch with CUDA 12.1 support
echo   3. Increase epsilon to 16/255 (high protection mode)
echo   4. Increase iterations to 150
echo.

pause
echo.

REM ═══════════════════════════════════════════════════════════
echo STEP 1: Activate PhotoGuard Conda Environment
echo ═══════════════════════════════════════════════════════════
echo.
call conda activate photoguard
echo ✓ PhotoGuard environment activated
echo.

REM ═══════════════════════════════════════════════════════════
echo STEP 2: Install PyTorch with CUDA Support
echo ═══════════════════════════════════════════════════════════
echo.
echo Uninstalling CPU-only PyTorch (if exists)...
pip uninstall torch torchvision torchaudio -y

echo.
echo Installing PyTorch with CUDA 12.1...
echo (This will download ~2-3GB on first run)
echo.
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

echo.
echo Verifying GPU detection...
python -c "import torch; print('✓ CUDA Available:', torch.cuda.is_available()); print('✓ GPU:', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'Not detected')"

echo.
pause
echo.

REM ═══════════════════════════════════════════════════════════
echo STEP 3: Test PhotoGuard with GPU + Higher Protection
echo ═══════════════════════════════════════════════════════════
echo.

REM Delete old protected image to force re-protection
if exist "output\photoguard\photo1_resized_protected.jpg" (
    echo Removing old protected image...
    del "output\photoguard\photo1_resized_protected.jpg"
)

echo.
echo Applying HIGH protection with GPU acceleration...
echo.

REM Run with HIGH mode (epsilon=16/255, iterations=150)
python external_repos\photoguard\run_photoguard.py photo1_resized.jpg output\photoguard\photo1_resized_protected.jpg --mode high

if errorlevel 1 (
    echo.
    echo ❌ Protection failed!
    pause
    exit /b 1
)

echo.
pause
echo.

REM ═══════════════════════════════════════════════════════════
echo STEP 4: Re-test Against SD 1.5
echo ═══════════════════════════════════════════════════════════
echo.

echo Testing new protection strength against SD 1.5...
echo.

python verification\test_sd15.py photo1_resized.jpg output\photoguard\photo1_resized_protected.jpg

set RESULT=%errorlevel%

echo.
echo ════════════════════════════════════════════════════════
if %RESULT% equ 0 (
    echo ✅ SUCCESS: Protection now working with GPU!
) else (
    echo ⚠ Check results - may need even higher epsilon
)
echo ════════════════════════════════════════════════════════

pause
exit /b %RESULT%
