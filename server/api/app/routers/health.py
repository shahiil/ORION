"""
============================================================================
🏥 Health Check Router
============================================================================
These endpoints let you check if all services are running properly.
Docker uses the /health endpoint to know if the container is healthy.
============================================================================
"""

import os
import httpx
from fastapi import APIRouter, HTTPException

router = APIRouter()

# Get service URLs from environment variables (set in docker-compose.yml)
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
N8N_HOST = os.getenv("N8N_HOST", "http://localhost:5678")
COUCHDB_HOST = os.getenv("COUCHDB_HOST", "http://localhost:5984")


@router.get("/health")
async def health_check():
    """
    Basic health check - just confirms the API is running.
    Used by Docker health checks.
    """
    return {"status": "healthy", "service": "orion-api"}


@router.get("/health/all")
async def health_check_all():
    """
    Comprehensive health check - checks all connected services.
    Returns the status of each service (Ollama, n8n, CouchDB).
    
    This is useful for debugging connection issues.
    """
    services = {
        "api": {"status": "healthy", "url": "local"},
        "ollama": {"status": "unknown", "url": OLLAMA_HOST},
        "n8n": {"status": "unknown", "url": N8N_HOST},
        "couchdb": {"status": "unknown", "url": COUCHDB_HOST},
    }
    
    # Use async HTTP client for non-blocking requests
    async with httpx.AsyncClient(timeout=5.0) as client:
        
        # Check Ollama
        try:
            response = await client.get(f"{OLLAMA_HOST}/api/tags")
            if response.status_code == 200:
                services["ollama"]["status"] = "healthy"
                # Get list of installed models
                data = response.json()
                services["ollama"]["models"] = [m["name"] for m in data.get("models", [])]
            else:
                services["ollama"]["status"] = "unhealthy"
        except Exception as e:
            services["ollama"]["status"] = "unreachable"
            services["ollama"]["error"] = str(e)
        
        # Check n8n
        try:
            response = await client.get(f"{N8N_HOST}/healthz")
            services["n8n"]["status"] = "healthy" if response.status_code == 200 else "unhealthy"
        except Exception as e:
            services["n8n"]["status"] = "unreachable"
            services["n8n"]["error"] = str(e)
        
        # Check CouchDB
        try:
            response = await client.get(COUCHDB_HOST)
            if response.status_code == 200:
                services["couchdb"]["status"] = "healthy"
                services["couchdb"]["version"] = response.json().get("version")
            else:
                services["couchdb"]["status"] = "unhealthy"
        except Exception as e:
            services["couchdb"]["status"] = "unreachable"
            services["couchdb"]["error"] = str(e)
    
    # Determine overall status
    all_healthy = all(s["status"] == "healthy" for s in services.values())
    
    return {
        "overall": "healthy" if all_healthy else "degraded",
        "services": services
    }
