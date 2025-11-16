@echo off
REM Install watermarking dependencies

echo ============================================================
echo Installing Watermarking Dependencies
echo ============================================================
echo.

echo Installing required packages:
echo   - opencv-python (for DCT watermarking)
echo   - Pillow (for image handling)
echo   - numpy (for array operations)
echo.

pip install opencv-python>=4.8.0 Pillow>=10.0.0 numpy>=1.24.0

echo.
echo ============================================================
echo Installation Complete!
echo ============================================================
echo.
echo Testing imports...
python -c "import cv2; print('✓ OpenCV:', cv2.__version__)"
python -c "from PIL import Image; print('✓ Pillow:', Image.__version__)"
python -c "import numpy; print('✓ NumPy:', numpy.__version__)"

echo.
echo Dependencies are ready!
echo You can now run: .\test_watermark.bat
echo.
pause
