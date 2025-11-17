@echo off
REM DeepSafe Protection CLI
REM Complete image protection with multiple layers

if "%~1"=="" (
    echo ========================================
    echo   DeepSafe Protection Pipeline - CLI
    echo ========================================
    echo.
    echo Usage: protect.bat ^<input_image^> ^<output_image^> ^<owner_name^> [options]
    echo.
    echo Examples:
    echo   protect.bat photo.jpg protected.jpg "John Doe" --all
    echo   protect.bat photo.jpg protected.jpg "John Doe" --fawkes --photoguard
    echo   protect.bat photo.jpg protected.jpg "John Doe" --watermark
    echo.
    echo Options:
    echo   --all                   Apply all protections
    echo   --fawkes                Apply Fawkes face cloaking
    echo   --photoguard            Apply PhotoGuard anti-editing
    echo   --watermark             Apply watermark + C2PA
    echo   --fawkes-mode MODE      Fawkes level: low/mid/high (default: high)
    echo   --photoguard-mode MODE  PhotoGuard level: low/high (default: high)
    echo   --watermark-strength N  Watermark strength 5-20 (default: 15)
    echo.
    goto :eof
)

echo.
echo Starting protection pipeline...
echo.

python orchestrator\protection_pipeline.py %*

if errorlevel 1 (
    echo.
    echo ========================================
    echo ERROR: Protection failed!
    echo ========================================
    pause
)
