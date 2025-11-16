@echo off
REM Test photo1_resized.jpg with Fawkes and PhotoGuard protection modules

echo ============================================================
echo Testing photo1_resized.jpg with Protection Modules
echo ============================================================
echo.

set INPUT_IMAGE=photo1_resized.jpg
set OUTPUT_DIR=output

REM Create output directories
if not exist "%OUTPUT_DIR%\fawkes" mkdir "%OUTPUT_DIR%\fawkes"
if not exist "%OUTPUT_DIR%\photoguard" mkdir "%OUTPUT_DIR%\photoguard"

echo.
echo ============================================================
echo TEST 1: Fawkes (Face Cloaking)
echo ============================================================
echo Input: %INPUT_IMAGE%
echo Output: %OUTPUT_DIR%\fawkes\photo1_fawkes.jpg
echo.
call conda run -n fawkes python external_repos\fawkes\run_fawkes.py %INPUT_IMAGE% %OUTPUT_DIR%\fawkes\photo1_fawkes.jpg

echo.
echo.
echo ============================================================
echo TEST 2: PhotoGuard (Anti-Editing Protection)
echo ============================================================
echo Input: %INPUT_IMAGE%
echo Output: %OUTPUT_DIR%\photoguard\photo1_photoguard.jpg
echo Mode: medium
echo.
call conda run -n photoguard python external_repos\photoguard\run_photoguard.py %INPUT_IMAGE% %OUTPUT_DIR%\photoguard\photo1_photoguard.jpg --mode medium

echo.
echo.
echo ============================================================
echo ALL TESTS COMPLETE!
echo ============================================================
echo.
echo Your protected images are in:
echo - Fawkes:     %OUTPUT_DIR%\fawkes\photo1_fawkes.jpg
echo - PhotoGuard: %OUTPUT_DIR%\photoguard\photo1_photoguard.jpg
echo.
pause
