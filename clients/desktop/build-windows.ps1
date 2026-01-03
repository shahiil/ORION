# ============================================
# ORION Desktop - Windows Installer Builder
# ============================================

Write-Host "============================================" -ForegroundColor Cyan
Write-Host " ORION Desktop - Windows Installer Builder" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "This will:" -ForegroundColor Yellow
Write-Host "1. Install dependencies" -ForegroundColor White
Write-Host "2. Build the React app" -ForegroundColor White
Write-Host "3. Create Windows installer (.exe)" -ForegroundColor White
Write-Host ""
Read-Host "Press Enter to continue"

Write-Host ""
Write-Host "[1/3] Installing dependencies..." -ForegroundColor Green
npm install

Write-Host ""
Write-Host "[2/3] Building React app..." -ForegroundColor Green
npm run build

Write-Host ""
Write-Host "[3/3] Creating Windows installer..." -ForegroundColor Green
npm run electron:build:win

Write-Host ""
Write-Host "============================================" -ForegroundColor Green
Write-Host " BUILD COMPLETE!" -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Green
Write-Host ""
Write-Host "Your installer is ready at:" -ForegroundColor Yellow
Write-Host "dist\ORION Setup 0.1.0.exe" -ForegroundColor Cyan
Write-Host ""
Write-Host "Double-click to install ORION on your system." -ForegroundColor White
Write-Host ""
Read-Host "Press Enter to exit"
