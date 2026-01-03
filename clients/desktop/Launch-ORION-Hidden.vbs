' ============================================================================
' 🛰️ ORION Silent Launcher - No CMD Window
' ============================================================================
' This VBS script launches ORION without showing any console windows

Set WshShell = CreateObject("WScript.Shell")

' Get the directory where this script is located
ScriptDir = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName)

' Launch PowerShell script hidden (WindowStyle 0 = Hidden)
WshShell.Run "powershell.exe -ExecutionPolicy Bypass -WindowStyle Hidden -File """ & ScriptDir & "\Start-ORION.ps1""", 0, False
