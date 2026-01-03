@echo off
REM ============================================================================
REM 🛰️ ORION Desktop Launcher
REM ============================================================================
REM This script starts the ORION desktop app
REM ============================================================================

cd /d "%~dp0"

echo.
echo ┌──────────────────────────────────────────────────────┐
echo │  🛰️  ORION - Desktop Application                     │
echo │  Omnipresent Relay for Integrated Operations        │
echo └──────────────────────────────────────────────────────┘
echo.
echo [1/3] Checking Docker...

docker ps >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Docker is not running!
    echo.
    echo Please start Docker Desktop and try again.
    pause
    exit /b 1
)

echo ✅ Docker is running
echo.
echo [2/3] Checking ORION server...

curl -s http://localhost:8000/health >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠️  Server not responding, starting it...
    cd ..\..\server
    docker-compose up -d orion-api orion-couchdb orion-n8n
    cd ..\clients\desktop
    echo ✅ Server started
) else (
    echo ✅ Server is running
)

echo.
echo [3/3] Launching ORION Desktop...
echo.

start /B npm run electron

echo.
echo 🚀 ORION Desktop is starting...
echo    A window will open in a few seconds.
echo.
echo    To stop: Close the ORION window
echo.

timeout /t 3 >nul
