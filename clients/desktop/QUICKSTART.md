# 🚀 QUICK START GUIDE - ORION Desktop

## ✨ EASIEST WAY TO RUN ORION (No installer needed!)

### **Step 1: Create Desktop Shortcut** (One-time setup)

Open PowerShell in THIS folder and run:

```powershell
.\Create-Shortcut.ps1
```

This creates an "ORION" icon on your Desktop!

---

### **Step 2: Launch ORION**

**Option A: Desktop Shortcut**
- Double-click the "ORION" icon on your desktop

**Option B: Direct Launch**  
- Double-click `Start-ORION.ps1` in this folder

**Option C: Command Line**
```powershell
.\Start-ORION.ps1
```

---

## 🎯 What Happens When You Launch

1. ✅ Checks if Docker is running
2. ✅ Starts ORION server (if not running)
3. ✅ Opens the ORION desktop app
4. 🎉 You're ready to chat with AI!

---

## 📝 First Time Running?

The first launch will:
- Build the React app (takes 1-2 minutes)
- Then open the Electron window

Subsequent launches are instant!

---

## ⚙️ Making ORION Always Available

### Add to Start Menu:
1. Right-click `Start-ORION.ps1`
2. Send to → Desktop (create shortcut)
3. Cut the shortcut
4. Press `Win + R` → type `shell:programs` → Enter
5. Paste the shortcut there

Now you can search "ORION" in Windows Start!

### Auto-start on Windows Login:
1. Press `Win + R` → type `shell:startup` → Enter
2. Copy the desktop shortcut here
3. ORION will launch automatically when you log in

---

## 🐛 Troubleshooting

**"Docker is not running"**
- Start Docker Desktop first

**"Server not responding"**
- The script will auto-start it
- Wait 30 seconds and try again

**"Build errors"**
- Run: `npm install` in this folder
- Then try again

**App doesn't open**
- Check if port 3000 is free
- Try: `npm run electron` manually

---

## 📦 Want a Real Installer?

If you want a proper `.exe` installer with Windows integration:

```powershell
# First, make sure dependencies are installed
npm install

# Then build the installer
npm run electron:build:win
```

The installer will be created in: `dist/ORION Setup 0.1.0.exe`

---

##Files in this folder:

- `Start-ORION.ps1` - Main launcher script
- `Create-Shortcut.ps1` - Creates desktop shortcut
- `ORION.bat` - Batch file alternative
- `package.json` - Project configuration

---

**That's it! Enjoy ORION! 🛰️**
