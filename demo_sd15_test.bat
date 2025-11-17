@echo off
REM Quick SD 1.5 Protection Demo
REM Shows that PhotoGuard protection actually works

echo ╔════════════════════════════════════════════════════════╗
echo ║  PhotoGuard vs Stable Diffusion 1.5 - PROOF OF WORK  ║
echo ╚════════════════════════════════════════════════════════╝
echo.

REM Activate photoguard conda environment
call conda activate photoguard
echo ✓ PhotoGuard environment activated
echo.

REM Use existing test image
set TEST_IMAGE=photo1_resized.jpg
set OUTPUT_DIR=output\photoguard
set PROTECTED_IMAGE=%OUTPUT_DIR%\photo1_resized_protected.jpg

if not exist "%TEST_IMAGE%" (
    echo ❌ ERROR: Test image not found: %TEST_IMAGE%
    echo.
    echo Please ensure photo1_resized.jpg is in the project root.
    pause
    exit /b 1
)

echo 📸 Test Image: %TEST_IMAGE%
echo.

REM Step 1: Apply PhotoGuard Protection
echo ════════════════════════════════════════════════════════
echo STEP 1: Apply PhotoGuard Protection
echo ════════════════════════════════════════════════════════
echo.

if exist "%PROTECTED_IMAGE%" (
    echo ℹ Protected image already exists, skipping...
    echo Using: %PROTECTED_IMAGE%
    echo.
) else (
    echo Applying PhotoGuard adversarial perturbations...
    echo (This takes ~30-60 seconds)
    echo.
    
    python external_repos\photoguard\run_photoguard.py "%TEST_IMAGE%" "%PROTECTED_IMAGE%" --mode medium
    
    if errorlevel 1 (
        echo.
        echo ❌ PhotoGuard protection failed!
        pause
        exit /b 1
    )
    
    echo.
    echo ✅ Protected image created: %PROTECTED_IMAGE%
    echo.
)

REM Step 2: Check Dependencies
echo ════════════════════════════════════════════════════════
echo STEP 2: Check SD 1.5 Dependencies
echo ════════════════════════════════════════════════════════
echo.

echo Checking for diffusers library...
python -c "import diffusers; print('✓ diffusers version:', diffusers.__version__)" 2>nul

if errorlevel 1 (
    echo ⚠ diffusers not installed
    echo.
    echo Installing SD 1.5 testing dependencies...
    echo (This will download ~3-5GB on first run - models are cached)
    echo.
    pip install diffusers transformers accelerate
    echo.
) else (
    echo.
)

REM Step 3: Run SD 1.5 VAE Test
echo ════════════════════════════════════════════════════════
echo STEP 3: Test Against Stable Diffusion 1.5
echo ════════════════════════════════════════════════════════
echo.
echo 🧪 Testing if SD 1.5 can encode/decode the protected image...
echo.
echo This proves whether the adversarial perturbations work!
echo.
echo ⏱ This will take 1-2 minutes (longer on first run)
echo.

python verification\test_sd15.py "%TEST_IMAGE%" "%PROTECTED_IMAGE%"

set RESULT=%errorlevel%

echo.
echo ════════════════════════════════════════════════════════
echo RESULTS
echo ════════════════════════════════════════════════════════
echo.

if %RESULT% equ 0 (
    echo ✅ SUCCESS: PhotoGuard protection is WORKING!
    echo.
    echo The protected image successfully disrupts SD 1.5's VAE encoder.
    echo This means SD 1.5 cannot properly edit the protected image.
    echo.
) else (
    echo ⚠ WEAK PROTECTION: Protection strength is low
    echo.
    echo Consider increasing protection strength:
    echo   - Change mode to 'high' in PhotoGuard
    echo   - Increase epsilon to 16/255
    echo   - Increase iterations to 150+
    echo.
)

echo 📊 Visual Comparisons:
echo    output\verification\sd15_vae\vae_reconstruction_comparison.png
echo.
echo 📄 Detailed Results:
echo    output\verification\sd15_test_results.json
echo.
echo ════════════════════════════════════════════════════════
echo.

pause
exit /b %RESULT%
