"""
============================================================================
🛰️ ORION API - Main Application Entry Point
============================================================================
This is the heart of your backend. It creates the FastAPI app and sets up
all the routes (endpoints) that clients can call.

Run locally (without Docker):
    uvicorn app.main:app --reload

Access the interactive docs at:
    http://localhost:8000/docs
============================================================================
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

# Import routers (we'll create these next)
from app.routers import health, chat, sync
from app.services.mongodb import connect_mongodb, close_mongodb


# ============================================================================
# 🔄 LIFESPAN EVENTS - Startup & Shutdown
# ============================================================================
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Handle startup and shutdown events."""
    # Startup
    print("🚀 ORION API starting up...")
    await connect_mongodb()
    yield
    # Shutdown
    print("🛑 ORION API shutting down...")
    await close_mongodb()


# ============================================================================
# 🚀 CREATE THE APP
# ============================================================================
app = FastAPI(
    title="🛰️ ORION API",
    description="""
    **Omnipresent Relay for Integrated Operations & Networking**
    
    A cybersecurity-focused AI assistant API.
    
    ## Features
    - 🤖 Chat with local AI models (Ollama)
    - 🔄 Sync data across devices (CouchDB)
    - ⚡ Trigger automation workflows (n8n)
    - 🍃 MongoDB for persistent storage
    """,
    version="0.1.0",
    docs_url="/docs",      # Swagger UI at /docs
    redoc_url="/redoc",    # ReDoc at /redoc
    lifespan=lifespan,
)

# ============================================================================
# 🌐 CORS MIDDLEWARE
# ============================================================================
# CORS (Cross-Origin Resource Sharing) allows your web/mobile apps to call 
# this API from different domains/ports.
#
# For development, we allow all origins (*).
# ⚠️ In production, replace "*" with your actual domain!
# ============================================================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],              # Which domains can call this API
    allow_credentials=True,           # Allow cookies/auth headers
    allow_methods=["*"],              # Allow all HTTP methods
    allow_headers=["*"],              # Allow all headers
)

# ============================================================================
# 📍 REGISTER ROUTERS
# ============================================================================
# Routers organize your API into logical groups.
# Each router handles a specific set of endpoints.
# ============================================================================
app.include_router(health.router, tags=["Health"])
app.include_router(chat.router, prefix="/api/v1", tags=["AI Chat"])
app.include_router(sync.router, prefix="/api/v1", tags=["Data Sync"])


# ============================================================================
# 🏠 ROOT ENDPOINT
# ============================================================================
@app.get("/")
async def root():
    """
    Root endpoint - Returns a welcome message.
    This is useful to quickly check if the API is running.
    """
    return {
        "message": "🛰️ Welcome to ORION API",
        "status": "online",
        "docs": "/docs",
        "version": "0.1.0"
    }
