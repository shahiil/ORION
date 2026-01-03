@echo off
echo ============================================
echo  ORION Desktop - Windows Installer Builder
echo ============================================
echo.
echo This will:
echo 1. Install dependencies
echo 2. Build the React app
echo 3. Create Windows installer (.exe)
echo.
pause

echo.
echo [1/3] Installing dependencies...
call npm install

echo.
echo [2/3] Building React app...
call npm run build

echo.
echo [3/3] Creating Windows installer...
call npm run electron:build:win

echo.
echo ============================================
echo  BUILD COMPLETE!
echo ============================================
echo.
echo Your installer is ready at:
echo dist\ORION Setup 0.1.0.exe
echo.
echo Double-click to install ORION on your system.
echo.
pause
