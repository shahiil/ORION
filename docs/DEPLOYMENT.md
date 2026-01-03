# 🚀 ORION Deployment Guide - Free Hosting Edition

With Groq API integration, ORION can now run on FREE hosting platforms! No GPU needed.

---

## 📊 Resource Requirements (After Groq Integration)

| Component | Memory | CPU | Cost |
|-----------|--------|-----|------|
| **OLD (Ollama)** | 24GB+ | 8+ cores | $50-200/month |
| **NEW (Groq)** | 512MB | 1 core | **$0/month** ✨ |

---

## 🎯 Quick Start (3 Steps)

### 1️⃣ Get Groq API Key (Free)
```bash
# Visit https://console.groq.com
# Sign up → Create API Key → Copy it
```

### 2️⃣ Configure Environment
```bash
cd server
cp .env.example .env
# Edit .env and add:
GROQ_API_KEY=gsk_your_actual_key_here
```

### 3️⃣ Start Minimal Server
```bash
# Only start API + Database + n8n (no Ollama)
docker-compose up -d orion-api orion-couchdb orion-n8n
```

**That's it!** Your API is running on http://localhost:8000

---

## ☁️ Free Hosting Options

### Option A: Render.com (Recommended for Beginners)

**Pros:**
- ✅ 100% Free tier
- ✅ Auto-deploy from GitHub
- ✅ Free SSL certificates
- ✅ No credit card needed

**Cons:**
- ⚠️ Sleeps after 15min inactivity (wakes in ~30s)
- ⚠️ 512MB RAM limit (perfect for us!)

**Deploy Steps:**
```bash
1. Push ORION to GitHub
2. Go to render.com → New → Web Service
3. Connect your GitHub repo
4. Settings:
   - Environment: Docker
   - Build Command: (leave empty, uses Dockerfile)
   - Start Command: (leave empty)
   - Environment Variables:
     * GROQ_API_KEY = your_key
     * COUCHDB_USER = admin
     * COUCHDB_PASSWORD = your_password
5. Click "Create Web Service"
```

**URL:** Your API will be at: `https://orion-xxx.onrender.com`

---

### Option B: Railway.app

**Pros:**
- ✅ $5 free credit per month
- ✅ No sleep (stays awake)
- ✅ Very fast deployments
- ✅ Great logs & monitoring

**Cons:**
- ⚠️ Requires credit card (for $5 trial)
- ⚠️ Credit expires monthly

**Deploy Steps:**
```bash
1. Push to GitHub
2. railway.app → New Project → Deploy from GitHub
3. Select your repo
4. Add environment variables (same as Render)
5. Deploy!
```

---

### Option C: Oracle Cloud Free Tier (Best for 24/7)

**Pros:**
- ✅ Always free (forever)
- ✅ 24GB RAM, 4 ARM CPUs
- ✅ Runs 24/7 with no sleep
- ✅ Can run Ollama too (for offline mode)

**Cons:**
- ⚠️ Requires credit card verification
- ⚠️ Harder to set up (need Linux knowledge)
- ⚠️ ARM architecture (some images may not work)

**Deploy Steps:**
```bash
# After creating Oracle free tier instance:
ssh ubuntu@your-oracle-ip

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker ubuntu

# Clone ORION
git clone https://github.com/yourusername/ORION.git
cd ORION/server

# Configure
cp .env.example .env
nano .env  # Add your GROQ_API_KEY

# Start services
docker-compose up -d

# Open firewall (Oracle Cloud Console)
# Ingress Rules: Allow TCP 8000, 5678, 5984
```

---

### Option D: Android Phone via Termux (Coolest!)

**Pros:**
- ✅ Free hardware you already own
- ✅ Now viable (Groq does the AI, not phone)
- ✅ Portable server in your pocket
- ✅ No cooling issues (phone stays cool)

**Cons:**
- ⚠️ Battery drain (keep plugged in)
- ⚠️ Not reliable for public APIs
- ⚠️ Limited by phone's RAM

**Setup:**
```bash
# Install Termux from F-Droid (not Play Store!)
# Inside Termux:

pkg update && pkg upgrade
pkg install root-repo
pkg install docker docker-compose git

# Clone ORION
git clone https://github.com/yourusername/ORION.git
cd ORION/server

# Configure
cp .env.example .env
nano .env  # Add GROQ_API_KEY

# Start (minimal - no Ollama!)
docker-compose up -d orion-api orion-couchdb

# Your phone is now a server!
# Access via phone's IP: http://192.168.x.x:8000
```

**Pro Tip:** Use Tailscale on your phone for secure remote access!

---

## 🔄 Offline Mode (Optional)

Want AI to work without internet? Enable Ollama fallback:

```bash
# 1. Uncomment ollama section in docker-compose.yml
# 2. Start all services:
docker-compose up -d

# 3. Pull a model:
docker exec -it orion-ollama ollama pull llama3

# 4. Set AI mode in .env:
AI_MODE=auto   # Auto-switch between Groq (online) and Ollama (offline)
```

**Behavior:**
- ⚡ **Online:** Uses Groq (1-2 second responses)
- 🐌 **Offline:** Falls back to Ollama (10-30 second responses)

---

## 🧪 Testing Your Deployment

```bash
# Test health
curl https://your-api-url.com/health

# Test AI chat
curl -X POST https://your-api-url.com/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Hello ORION! Are you alive?"
  }'

# Check models
curl https://your-api-url.com/api/v1/models
```

---

## 💰 Cost Breakdown

### Traditional Setup (GPU Server)
```
VPS with GPU:          $100/month
OR
VPS with 24GB RAM:     $30/month
Bandwidth:             $5/month
─────────────────────
Total:                 $35-105/month
```

### ORION + Groq (This Setup)
```
Render.com Free Tier:  $0/month
Groq API Free Tier:    $0/month
─────────────────────
Total:                 $0/month ✨
```

**Limitations:** 
- Groq free tier: 30 requests/min (plenty for personal use)
- If you need more, paid Groq is still cheaper than GPU server!

---

## 🔐 Security Notes

**For Production:**
1. Change default passwords in `.env`
2. Add proper authentication to your API
3. Use HTTPS (Render provides this automatically)
4. Rate limit your endpoints
5. Don't expose CouchDB port publicly

**Example `.env` for production:**
```bash
GROQ_API_KEY=gsk_xxxxxxxxxxxxx
COUCHDB_USER=admin
COUCHDB_PASSWORD=super_secure_random_password_here
API_SECRET_KEY=$(openssl rand -hex 32)
```

---

## 📊 Monitoring

**Render.com:**
- Built-in logs & metrics dashboard
- Email alerts for crashes

**Railway:**
- Real-time logs
- Resource usage graphs

**Oracle Cloud:**
- Use Docker logs: `docker-compose logs -f`
- Install Portainer for web UI: `docker run -d -p 9000:9000 --name portainer portainer/portainer-ce`

---

## 🆘 Troubleshooting

### "Cannot connect to Groq"
- Check your API key in `.env`
- Verify internet connection
- Check Groq status: https://status.groq.com

### "No AI available"
- If online: Check GROQ_API_KEY
- If offline: Uncomment Ollama in docker-compose.yml
- Force mode: Send `"force_mode": "groq"` or `"ollama"` in request

### "Memory limit exceeded"
- Reduce to minimal services only
- Remove Ollama if not using offline mode
- On Render: 512MB limit (our API uses ~300MB)

---

## 🎓 Next Steps

1. ✅ Deploy API to Render/Railway/Oracle
2. 🔜 Build Desktop Client (Electron/Tauri)
3. 🔜 Build Mobile App (React Native)
4. 🔜 Set up n8n automation workflows
5. 🔜 Configure CouchDB sync on clients

---

**Need help?** Check the logs:
```bash
docker-compose logs -f orion-api
```

Happy deploying! 🚀
