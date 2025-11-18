@echo off
echo ========================================
echo DeepSafe - Clean Start Frontend
echo ========================================
echo.
echo Cleaning Next.js cache...
cd frontend

REM Force remove .next folder
if exist .next (
    echo Removing .next folder...
    rmdir /s /q .next
    timeout /t 1 /nobreak >nul
)

echo.
echo Starting Next.js dev server...
echo Frontend will be available at: http://localhost:3000
echo.

npm run dev
