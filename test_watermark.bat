@echo off
REM Test watermarking module

echo ============================================================
echo Testing Watermarking (Invisible + C2PA Metadata)
echo ============================================================
echo.

set INPUT_IMAGE=photo1_resized.jpg
set OUTPUT_DIR=output\watermark

if not exist "%OUTPUT_DIR%" mkdir "%OUTPUT_DIR%"

echo Input:  %INPUT_IMAGE%
echo Output: %OUTPUT_DIR%\photo1_watermarked.jpg
echo.
echo This will apply:
echo   1. Invisible DCT-based watermark
echo   2. C2PA metadata (authenticity proof)
echo.

python watermark\apply_watermark.py %INPUT_IMAGE% %OUTPUT_DIR%\photo1_watermarked.jpg --text "DeepSafe Protected" --strength 10

echo.
echo ============================================================
echo WATERMARKING TEST COMPLETE!
echo ============================================================
echo.
if exist "%OUTPUT_DIR%\photo1_watermarked.jpg" (
    echo ✓ Watermarked image: %OUTPUT_DIR%\photo1_watermarked.jpg
    if exist "%OUTPUT_DIR%\photo1_watermarked_metadata.json" (
        echo ✓ C2PA metadata: %OUTPUT_DIR%\photo1_watermarked_metadata.json
    )
) else (
    echo ✗ Watermarking failed - check errors above
)
echo.
pause
