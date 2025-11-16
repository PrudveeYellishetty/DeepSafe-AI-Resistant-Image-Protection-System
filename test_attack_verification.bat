@echo off
echo ======================================================================
echo DEEPSAFE - ATTACK VERIFICATION TEST
echo ======================================================================
echo.
echo This test will prove your protection works by attacking it with AI models!
echo.
echo Testing:
echo   1. OpenCV Haar Cascade (face detection)
echo   2. MTCNN (deep learning detection)
echo   3. YOLOv5 (object detection) - if installed
echo   4. DeepFace (face recognition) - if installed
echo.
echo ======================================================================
echo.

REM Check if images exist
if not exist "photo1_resized.jpg" (
    echo ERROR: photo1_resized.jpg not found!
    echo Please place your test image in the project root.
    pause
    exit /b 1
)

if not exist "output\complete\photo1_fully_protected.jpg" (
    echo ERROR: Protected image not found!
    echo Run test_complete_protection.bat first to create protected image.
    pause
    exit /b 1
)

echo Running attack verification...
echo.

REM Run verification
"C:/Program Files/Python313/python.exe" verification/attack_test.py photo1_resized.jpg output/complete/photo1_fully_protected.jpg --output output/verification/attack_results.json

echo.
echo ======================================================================
echo VERIFICATION COMPLETE
echo ======================================================================
echo.
echo Results saved to: output\verification\attack_results.json
echo.
echo Press any key to exit...
pause > nul
