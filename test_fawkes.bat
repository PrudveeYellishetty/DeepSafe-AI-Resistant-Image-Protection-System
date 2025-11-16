@echo off
REM Test photo1_resized.jpg with Fawkes only

echo ============================================================
echo TEST 1: Fawkes (Face Cloaking)
echo ============================================================
echo.

set INPUT_IMAGE=photo1_resized.jpg
set OUTPUT_DIR=output\fawkes

if not exist "%OUTPUT_DIR%" mkdir "%OUTPUT_DIR%"

echo Input:  %INPUT_IMAGE%
echo Output: %OUTPUT_DIR%\photo1_fawkes.jpg
echo.

call conda run -n fawkes python external_repos\fawkes\run_fawkes.py %INPUT_IMAGE% %OUTPUT_DIR%\photo1_fawkes.jpg

echo.
echo ============================================================
echo FAWKES TEST COMPLETE!
echo ============================================================
echo.
if exist "%OUTPUT_DIR%\photo1_fawkes.jpg" (
    echo ✓ Protected image saved: %OUTPUT_DIR%\photo1_fawkes.jpg
) else (
    echo ✗ Protection failed - check errors above
)
echo.
pause
