# 🚀 ORION Windows Installation Guide

Follow these steps to install ORION as a proper Windows application.

## 📦 Step 1: Build the Installer

### Option A: Using PowerShell (Recommended)
```powershell
cd "d:\Personal Projects\ORION\clients\desktop"
.\build-windows.ps1
```

### Option B: Using Command Prompt
```cmd
cd "d:\Personal Projects\ORION\clients\desktop"
build-windows.bat
```

### Option C: Manual Build
```powershell
cd "d:\Personal Projects\ORION\clients\desktop"
npm install
npm run build
npm run electron:build:win
```

**This will take 5-10 minutes** and create:
- `dist/ORION Setup 0.1.0.exe` - Windows installer

---

## 💻 Step 2: Install ORION

1. Navigate to: `d:\Personal Projects\ORION\clients\desktop\dist`
2. Double-click: **ORION Setup 0.1.0.exe**
3. Follow the installation wizard:
   - Choose installation directory (default: `C:\Users\YourName\AppData\Local\Programs\ORION`)
   - ✅ Create desktop shortcut
   - ✅ Create Start Menu shortcut
4. Click **Install**

---

## 🎯 Step 3: Using ORION

### Launch Methods:

**Method 1: Desktop Icon**
- Double-click the ORION icon on your desktop

**Method 2: Start Menu**
- Press `Win` key
- Type "ORION"
- Click the ORION app

**Method 3: Windows Search**
- Press `Win + S`
- Type "ORION"
- Press Enter

---

## 🔄 Step 4: Auto-Start Server on Windows Boot

### Enable Docker Auto-Start:

1. **Open Docker Desktop Settings:**
   - Right-click Docker icon in system tray
   - Settings → General
   - ✅ Enable "Start Docker Desktop when you log in"
   - ✅ Enable "Use Docker Compose V2"

2. **Your containers are already configured to auto-restart:**
   ```yaml
   restart: unless-stopped  # Already set in docker-compose.yml
   ```

3. **Test it:**
   ```powershell
   # Restart your computer
   # Docker will auto-start
   # Your server will auto-start
   
   # Verify:
   docker ps
   ```

---

## 🎨 What You'll Get

✅ **Desktop Icon** - Double-click to launch  
✅ **Start Menu Entry** - Search "ORION" in Windows  
✅ **Auto-Updates** - Can be configured later  
✅ **Uninstaller** - In Windows Add/Remove Programs  

---

## 🛠️ Optional: Advanced Auto-Start

If you want ORION app to also auto-start:

1. Press `Win + R`
2. Type: `shell:startup`
3. Create shortcut to: `C:\Users\YourName\AppData\Local\Programs\ORION\ORION.exe`

---

## 📝 File Locations After Install

| Item | Location |
|------|----------|
| **Installed App** | `C:\Users\YourName\AppData\Local\Programs\ORION\` |
| **Desktop Shortcut** | `C:\Users\YourName\Desktop\ORION.lnk` |
| **Start Menu** | `C:\ProgramData\Microsoft\Windows\Start Menu\Programs\ORION` |
| **User Data** | `C:\Users\YourName\AppData\Roaming\orion-desktop\` |

---

## ⚠️ Troubleshooting

### "Windows protected your PC" warning:
- Click "More info"
- Click "Run anyway"
- (This happens because the app isn't code-signed - normal for personal projects)

### Server not connecting:
```powershell
# Check if Docker is running
docker ps

# Start server if needed
cd "d:\Personal Projects\ORION\server"
docker-compose up -d
```

---

## 🎉 Quick Start After Install

1. ✅ Docker Desktop running (auto-starts)
2. ✅ Server running (auto-starts with Docker)
3. 🖱️ Double-click ORION icon
4. 💬 Start chatting with AI!

---

**Ready to build? Run the build script now! 🚀**
