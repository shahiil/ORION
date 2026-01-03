# 🛰️ ORION - Omnipresent Relay for Integrated Operations & Networking

A cybersecurity-focused, offline-first AI assistant that syncs across devices.

## 📁 Project Structure

```
ORION/
├── server/                    # 🧠 The Brain - Backend Services
│   ├── api/                   # FastAPI Backend
│   │   ├── app/
│   │   │   ├── __init__.py
│   │   │   ├── main.py        # FastAPI entry point
│   │   │   ├── routers/       # API route handlers
│   │   │   ├── services/      # Business logic
│   │   │   ├── models/        # Data models
│   │   │   └── utils/         # Helper functions
│   │   ├── requirements.txt
│   │   └── Dockerfile
│   ├── ollama/                # AI Model configs
│   ├── n8n/                   # Workflow automation data
│   ├── couchdb/               # Database configs
│   └── docker-compose.yml     # 🐳 Main orchestration file
│
├── clients/                   # 💻📱 The Body - User Interfaces
│   ├── desktop/               # Electron/Tauri Desktop App
│   │   ├── src/
│   │   ├── public/
│   │   └── package.json
│   └── mobile/                # React Native Android App
│       ├── src/
│       └── package.json
│
├── shared/                    # 🔗 Shared code/configs
│   ├── constants/
│   └── types/
│
├── docs/                      # 📚 Documentation
│   ├── setup.md
│   └── api.md
│
└── scripts/                   # 🔧 Utility scripts
    ├── setup.sh
    └── deploy.sh
```

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose installed
- 8GB+ RAM recommended (for AI models)

### Start the Server
```bash
cd server
docker-compose up -d
```

### Access Services
- **FastAPI Backend**: http://localhost:8000
- **FastAPI Docs**: http://localhost:8000/docs
- **n8n Automation**: http://localhost:5678
- **CouchDB Admin**: http://localhost:5984/_utils
- **Ollama API**: http://localhost:11434

## 🔧 Tech Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| Backend API | FastAPI (Python) | Handle requests & orchestrate services |
| AI Engine | Ollama | Run local LLMs (Llama 3, Mistral) |
| Automation | n8n | Workflow automation |
| Database | CouchDB | Offline-first sync |
| Desktop | Electron/Tauri | Kali Linux client |
| Mobile | React Native | Android client |

## 📝 License
MIT License
