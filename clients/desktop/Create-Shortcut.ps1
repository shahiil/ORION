# ============================================================================
# 🛰️ Create Desktop Shortcut for ORION
# ============================================================================

Write-Host "Creating ORION Desktop Shortcut..." -ForegroundColor Cyan

$WScriptShell = New-Object -ComObject WScript.Shell
$Desktop = [System.Environment]::GetFolderPath('Desktop')
$Shortcut = $WScriptShell.CreateShortcut("$Desktop\ORION.lnk")

# Set shortcut properties - Use VBS launcher for hidden window
$Shortcut.TargetPath = "wscript.exe"
$Shortcut.Arguments = "`"$PSScriptRoot\Launch-ORION-Hidden.vbs`""
$Shortcut.WorkingDirectory = $PSScriptRoot
$Shortcut.Description = "ORION - Cybersecurity AI Assistant"
$Shortcut.WindowStyle = 1  # Normal window

# Save shortcut
$Shortcut.Save()

Write-Host "✅ Shortcut created on Desktop!" -ForegroundColor Green
Write-Host ""
Write-Host "You can now:" -ForegroundColor Yellow
Write-Host "  1. Double-click 'ORION' on your Desktop" -ForegroundColor White
Write-Host "  2. Search for 'ORION' in Windows Start Menu" -ForegroundColor White
Write-Host ""
Write-Host "Press any key to exit..."
$null = $Host.UI.RawUI.ReadKey('NoEcho,IncludeKeyDown')
