@echo off
REM Test photo1_resized.jpg with PhotoGuard only

echo ============================================================
echo TEST 2: PhotoGuard (Anti-Editing Protection)
echo ============================================================
echo.

set INPUT_IMAGE=photo1_resized.jpg
set OUTPUT_DIR=output\photoguard

if not exist "%OUTPUT_DIR%" mkdir "%OUTPUT_DIR%"

echo Input:  %INPUT_IMAGE%
echo Output: %OUTPUT_DIR%\photo1_photoguard.jpg
echo Mode:   medium
echo.
echo Note: This may take a few minutes...
echo.

call conda run -n photoguard python external_repos\photoguard\run_photoguard.py %INPUT_IMAGE% %OUTPUT_DIR%\photo1_photoguard.jpg --mode medium

echo.
echo ============================================================
echo PHOTOGUARD TEST COMPLETE!
echo ============================================================
echo.
if exist "%OUTPUT_DIR%\photo1_photoguard.jpg" (
    echo ✓ Protected image saved: %OUTPUT_DIR%\photo1_photoguard.jpg
) else (
    echo ✗ Protection failed - check errors above
)
echo.
pause
