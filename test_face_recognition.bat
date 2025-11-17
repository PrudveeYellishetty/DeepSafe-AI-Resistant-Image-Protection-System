@echo off
echo ======================================================================
echo FAWKES PROTECTION TEST - Face Recognition Attack
echo ======================================================================
echo.
echo This tests if Fawkes successfully protects identity!
echo.
echo What we're testing:
echo   - Can AI recognize WHO the person is?
echo   - Does protected face match original identity?
echo   - Are face embeddings shifted to different identity?
echo.
echo This is the CORRECT test for Fawkes protection!
echo ======================================================================
echo.

REM Check if DeepFace is installed
python -c "import deepface" 2>nul
if errorlevel 1 (
    echo DeepFace not installed!
    echo.
    echo Installing DeepFace for face recognition testing...
    echo This will download ~500MB of AI models on first use.
    echo.
    pip install deepface
    echo.
)

echo Running face recognition test...
echo.

python verification/test_face_recognition.py photo1_resized.jpg output/complete/photo1_fully_protected.jpg

echo.
echo ======================================================================
echo TEST COMPLETE
echo ======================================================================
echo.
pause
