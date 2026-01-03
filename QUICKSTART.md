# 🚀 ORION - Quick Start Guide

## ✅ What's Completed So Far

### Server (✅ Running)
- FastAPI backend with Groq AI integration
- CouchDB for offline-first data sync
- n8n for workflow automation
- Running at: http://localhost:8000

### Desktop App (⏳ Building...)
- Cyberpunk-themed Electron app
- React + TailwindCSS UI
- PouchDB offline capability
- Currently building Windows installer...

---

## 📦 BUILD YOUR WINDOWS INSTALLER

### Wait for the current build to complete, then run:

```powershell
cd "d:\Personal Projects\ORION\clients\desktop"
npm run electron:build:win
```

**This creates:**
- `dist/ORION Setup 0.1.0.exe` - Windows installer

---

## 💻 INSTALL & USE

### 1. Install ORION
- Navigate to `d:\Personal Projects\ORION\clients\desktop\dist`
- Double-click `ORION Setup 0.1.0.exe`
- Follow installation wizard
- ✅ Desktop shortcut will be created
- ✅ Start Menu entry will be added

### 2. Launch ORION
**Any of these methods:**
- Double-click desktop icon
- Press `Win` → Type "ORION" → Enter
- Start Menu → ORION

### 3. Server Auto-Start
**Enable Docker to start with Windows:**
1. Right-click Docker Desktop icon (system tray)
2. Settings → General
3. ✅ "Start Docker Desktop when you log in"

**Your server will auto-start because:**
- Containers have `restart: unless-stopped` policy
- When Docker starts, containers auto-start
- No manual intervention needed! 🎉

---

## 🎯 Complete Installation Path

```
You → Search "ORION" → Click Icon → App Opens → Connects to Server
                                                          ↓
                                            (Auto-running in Docker)
```

---

## 📁 Where Everything Lives

### Development Files (Source Code)
```
d:\Personal Projects\ORION\
├── server\              # API backend
│   ├── .env            # Your Groq API key
│   └── docker-compose.yml
├── clients\
│   └── desktop\        # Desktop app source
│       ├── src\
│       └── dist\       # Built installer (after build)
```

### After Installation
```
C:\Users\YourName\
├── Desktop\
│   └── ORION.lnk       # Desktop shortcut
├── AppData\Local\Programs\ORION\
│   └── ORION.exe       # Installed application
└── AppData\Roaming\orion-desktop\
    └── (user data & settings)
```

---

## ⚡ Daily Usage

### Starting ORION:
1. Double-click ORION icon (server auto-running via Docker)
2. Start chatting immediately!

### If Server Isn't Running:
```powershell
cd "d:\Personal Projects\ORION\server"
docker-compose up -d
```

### Check Server Status:
```powershell
docker ps
# Should show: orion-api, orion-couchdb, orion-n8n
```

---

## 🔧 Useful Commands

| Command | Purpose |
|---------|---------|
| `docker ps` | Check running containers |
| `docker-compose logs -f orion-api` | View API logs |
| `docker-compose restart orion-api` | Restart API |
| `curl http://localhost:8000/health` | Test API health |

---

## 🎨 Customization

### Change API Endpoint:
Edit in desktop app source:
```
d:\Personal Projects\ORION\clients\desktop\src\components\ChatInterface.jsx
```

Change:
```javascript
fetch('http://localhost:8000/api/v1/chat', ...)
```

To your deployed server URL if needed.

---

## 🆘 Troubleshooting

### "Server offline" in app:
```powershell
# Check Docker
docker ps

# Restart server
cd "d:\Personal Projects\ORION\server"
docker-compose restart
```

### "Cannot find ORION" in Windows search:
- Reinstall using the .exe installer
- Make sure installation completed successfully

### App won't open:
- Check if process is running: Task Manager → Details → ORION.exe
- Reinstall from dist folder

---

**Next Steps:**
1. ⏳ Wait for React build to complete
2. ✅ Run `npm run electron:build:win`
3. 📦 Install the .exe
4. 🎉 Enjoy ORION!
