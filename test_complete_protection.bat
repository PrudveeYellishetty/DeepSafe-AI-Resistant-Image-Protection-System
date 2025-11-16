@echo off
REM Complete protection pipeline: Fawkes + PhotoGuard + Watermarking

echo ============================================================
echo COMPLETE PROTECTION PIPELINE
echo ============================================================
echo.
echo This will apply ALL protection layers:
echo   1. Fawkes      - Face cloaking
echo   2. PhotoGuard  - Anti-editing protection
echo   3. Watermark   - Invisible watermark + C2PA metadata
echo.

set INPUT_IMAGE=photo1_resized.jpg
set OUTPUT_DIR=output\complete
set TEMP_DIR=temp

if not exist "%OUTPUT_DIR%" mkdir "%OUTPUT_DIR%"
if not exist "%TEMP_DIR%" mkdir "%TEMP_DIR%"

echo ============================================================
echo LAYER 1: Fawkes (Face Cloaking)
echo ============================================================
echo.
call conda run -n fawkes python external_repos\fawkes\run_fawkes.py %INPUT_IMAGE% %TEMP_DIR%\step1_fawkes.jpg

if not exist "%TEMP_DIR%\step1_fawkes.jpg" (
    echo ERROR: Fawkes failed
    pause
    exit /b 1
)

echo.
echo ============================================================
echo LAYER 2: PhotoGuard (Anti-Editing Protection)
echo ============================================================
echo.
call conda run -n photoguard python external_repos\photoguard\run_photoguard.py %TEMP_DIR%\step1_fawkes.jpg %TEMP_DIR%\step2_photoguard.jpg --mode medium

if not exist "%TEMP_DIR%\step2_photoguard.jpg" (
    echo ERROR: PhotoGuard failed
    pause
    exit /b 1
)

echo.
echo ============================================================
echo LAYER 3: Watermarking (Invisible + C2PA)
echo ============================================================
echo.
python watermark\apply_watermark.py %TEMP_DIR%\step2_photoguard.jpg %OUTPUT_DIR%\photo1_fully_protected.jpg --text "DeepSafe Protected" --methods Fawkes PhotoGuard --strength 10

echo.
echo ============================================================
echo COMPLETE PROTECTION APPLIED!
echo ============================================================
echo.
if exist "%OUTPUT_DIR%\photo1_fully_protected.jpg" (
    echo ✓ Fully protected image: %OUTPUT_DIR%\photo1_fully_protected.jpg
    echo.
    echo Protection layers applied:
    echo   ✓ Fawkes       - Identity protection
    echo   ✓ PhotoGuard   - Anti-editing protection
    echo   ✓ Watermark    - Invisible ownership mark
    echo   ✓ C2PA         - Authenticity metadata
    echo.
    if exist "%OUTPUT_DIR%\photo1_fully_protected_metadata.json" (
        echo ✓ Metadata file: %OUTPUT_DIR%\photo1_fully_protected_metadata.json
        echo.
        echo View metadata with:
        echo   type "%OUTPUT_DIR%\photo1_fully_protected_metadata.json"
    )
) else (
    echo ✗ Protection pipeline failed
)
echo.

REM Optional: Clean up temp files
choice /C YN /M "Clean up temporary files"
if %errorlevel% equ 1 (
    del /q "%TEMP_DIR%\step1_fawkes.jpg" 2>nul
    del /q "%TEMP_DIR%\step2_photoguard.jpg" 2>nul
    echo ✓ Temporary files cleaned
)

echo.
pause
