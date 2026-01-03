# 🖥️ ORION Desktop Client

A futuristic, cyberpunk-styled AI assistant desktop application for Kali Linux.

![ORION Desktop](https://img.shields.io/badge/Platform-Electron-blue) ![License](https://img.shields.io/badge/License-MIT-green)

## ✨ Features

- 🎨 **Cyberpunk/Jarvis UI** - Futuristic neon-styled interface
- 🤖 **AI Chat** - Powered by Groq API (cloud) with Ollama fallback (offline)
- 🔄 **Offline-First** - Works without internet, syncs when online (PouchDB)
- ⚡ **Lightning Fast** - Instant responses via Groq's API
- 🔒 **Secure** - All data encrypted and stored locally
- 📦 **Easy Install** - Downloadable as `.deb` package for Debian/Kali Linux

## 🚀 Quick Start

### Prerequisites

- Node.js 18+ and npm
- ORION server running (see `../../server/README.md`)

### Development Mode

```bash
# Navigate to desktop client
cd clients/desktop

# Install dependencies
npm install

# Start in development mode (opens Electron window)
npm run electron:dev
```

The app will connect to `http://localhost:8000` (your ORION API).

### Build for Production

```bash
# Build React app and create .deb package
npm run electron:build:linux

# The .deb file will be in: dist/orion_0.1.0_amd64.deb
```

### Install on Kali Linux

```bash
# Install the .deb package
sudo dpkg -i dist/orion_0.1.0_amd64.deb

# Fix dependencies if needed
sudo apt-get install -f

# Run ORION
orion
```

## 🔧 Available Scripts

| Command | Description |
|---------|-------------|
| `npm start` | Start React dev server (port 3000) |
| `npm run electron:dev` | Run in development (hot reload) |
| `npm run electron:build:linux` | Build `.deb` for Linux only |

---

**Built with ⚡ by cybersecurity enthusiasts, for cybersecurity professionals.**
