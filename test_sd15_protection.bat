@echo off
REM Stable Diffusion 1.5 Protection Test
REM Tests if PhotoGuard protection actually works against real SD 1.5

echo ========================================
echo STABLE DIFFUSION 1.5 PROTECTION TEST
echo ========================================
echo.

REM Check if test images exist
set TEST_ORIGINAL=test_images\photo1.jpg
set TEST_PROTECTED=output\photoguard\photo1_protected.jpg

if not exist "%TEST_ORIGINAL%" (
    echo ERROR: Original test image not found: %TEST_ORIGINAL%
    echo Please place a test image at: %TEST_ORIGINAL%
    pause
    exit /b 1
)

echo Step 1: Protect image with PhotoGuard
echo ----------------------------------------
if not exist "%TEST_PROTECTED%" (
    echo Running PhotoGuard protection...
    python pipeline\run_photoguard.py "%TEST_ORIGINAL%" "%TEST_PROTECTED%" --mode medium
    echo.
) else (
    echo Protected image already exists: %TEST_PROTECTED%
    echo.
)

echo Step 2: Install SD 1.5 dependencies (if needed)
echo ------------------------------------------------
echo Checking for diffusers library...
python -c "import diffusers" 2>nul
if errorlevel 1 (
    echo Installing diffusers, transformers, accelerate...
    pip install diffusers transformers accelerate --quiet
    echo.
) else (
    echo diffusers already installed
    echo.
)

echo Step 3: Run SD 1.5 VAE Reconstruction Test
echo -------------------------------------------
echo Testing if SD 1.5 can properly encode/decode the protected image...
echo This proves whether PhotoGuard protection is working!
echo.
python verification\test_sd15.py "%TEST_ORIGINAL%" "%TEST_PROTECTED%"

set TEST_RESULT=%errorlevel%

echo.
echo ========================================
if %TEST_RESULT% equ 0 (
    echo RESULT: PROTECTION WORKING ✓
    echo PhotoGuard successfully disrupts SD 1.5!
) else (
    echo RESULT: PROTECTION FAILED ✗
    echo Consider increasing protection strength
)
echo ========================================
echo.
echo Visual comparisons saved to: output\verification\sd15_vae\
echo Results saved to: output\verification\sd15_test_results.json
echo.

pause
exit /b %TEST_RESULT%
