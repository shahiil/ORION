# ============================================================================
# 🛰️ ORION Desktop Launcher (PowerShell)
# ============================================================================

$Host.UI.RawUI.WindowTitle = "ORION Launcher"

Write-Host ""
Write-Host "===============================================" -ForegroundColor Cyan
Write-Host "  ORION - Desktop Application" -ForegroundColor Cyan
Write-Host "  Omnipresent Relay for Integrated Operations" -ForegroundColor Cyan
Write-Host "===============================================" -ForegroundColor Cyan
Write-Host ""

# Change to script directory
Set-Location $PSScriptRoot

# Check Docker
Write-Host "[1/3] Checking Docker..." -ForegroundColor Yellow
try {
    docker ps 2>&1 | Out-Null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "[OK] Docker is running" -ForegroundColor Green
    } else {
        throw "Docker not running"
    }
} catch {
    Write-Host "[ERROR] Docker is not running!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please start Docker Desktop and try again." -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Check server
Write-Host ""
Write-Host "[2/3] Checking ORION server..." -ForegroundColor Yellow
try {
    $response = Invoke-WebRequest -Uri "http://localhost:8000/health" -UseBasicParsing -ErrorAction Stop -TimeoutSec 5
    Write-Host "[OK] Server is running" -ForegroundColor Green
} catch {
    Write-Host "[WARN] Server not responding, starting it..." -ForegroundColor Yellow
    Set-Location "..\..\server"
    docker-compose up -d orion-api orion-couchdb orion-n8n
    Set-Location "..\clients\desktop"
    Start-Sleep -Seconds 5
    Write-Host "[OK] Server started" -ForegroundColor Green
}

# Launch app
Write-Host ""
Write-Host "[3/3] Launching ORION Desktop..." -ForegroundColor Yellow
Write-Host ""
Write-Host "=> ORION Desktop is starting..." -ForegroundColor Cyan
Write-Host "   A window will open in a few seconds." -ForegroundColor Gray
Write-Host ""

# Check if build exists
if (-not (Test-Path "build/index.html")) {
    Write-Host "First-time setup: Building React app (this takes 2-3 minutes)..." -ForegroundColor Yellow
    npm run build
    if ($LASTEXITCODE -ne 0) {
        Write-Host "[ERROR] Build failed!" -ForegroundColor Red
        Read-Host "Press Enter to exit"
        exit 1
    }
}

# Start Electron
Write-Host "Starting Electron..." -ForegroundColor Gray
npm run electron

Write-Host ""
Write-Host "[OK] ORION closed." -ForegroundColor Green
Write-Host ""
