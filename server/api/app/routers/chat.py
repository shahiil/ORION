"""
============================================================================
🤖 AI Chat Router - Groq + Ollama Hybrid
============================================================================
Smart AI routing with speed and offline capability:

🚀 PRIMARY: Groq API (llama3-70b-8192)
   - Lightning fast responses (< 2 seconds)
   - Free tier: 30 requests/minute
   - Requires internet

🔄 FALLBACK: Ollama (local models)
   - Works offline
   - Slower but fully private
   - Automatic failover if Groq is down

How it works:
1. Client sends message to /api/v1/chat
2. Try Groq API first (if online)
3. If Groq fails, fall back to local Ollama
4. Return AI response to client
============================================================================
"""

import os
import httpx
from typing import Optional, List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from groq import Groq, GroqError
from app.services.mongodb import save_chat_message, get_chat_history, get_recent_sessions, get_chat_stats, delete_session
import uuid

router = APIRouter()

# Configuration from environment variables
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
AI_MODE = os.getenv("AI_MODE", "auto")  # auto, groq, ollama
PRIMARY_MODEL = os.getenv("PRIMARY_MODEL", "llama-3.3-70b-versatile")
FALLBACK_MODEL = os.getenv("FALLBACK_MODEL", "llama3")

# Initialize Groq client (if API key is available)
groq_client = Groq(api_key=GROQ_API_KEY) if GROQ_API_KEY else None

# Debug logging
print(f"🔧 GROQ_API_KEY present: {bool(GROQ_API_KEY)}")
print(f"🔧 GROQ_API_KEY length: {len(GROQ_API_KEY) if GROQ_API_KEY else 0}")
print(f"🔧 groq_client initialized: {groq_client is not None}")
print(f"🔧 PRIMARY_MODEL: {PRIMARY_MODEL}")
print(f"🔧 AI_MODE: {AI_MODE}")


# ============================================================================
# 📦 DATA MODELS (Pydantic)
# ============================================================================
# These define the shape of data coming in (requests) and going out (responses)
# FastAPI uses these for automatic validation and documentation
# ============================================================================

class ChatMessage(BaseModel):
    """A single message in a conversation."""
    role: str = Field(..., description="Who sent the message: 'user' or 'assistant'")
    content: str = Field(..., description="The message text")


class ChatRequest(BaseModel):
    """Request body for the chat endpoint."""
    message: str = Field(..., description="The user's message to the AI")
    model: Optional[str] = Field(default=None, description="Which AI model to use (auto-selects if not specified)")
    conversation_history: Optional[List[ChatMessage]] = Field(
        default=[], 
        description="Previous messages in the conversation (for context)"
    )
    system_prompt: Optional[str] = Field(
        default="You are ORION, an advanced AI assistant focused on cybersecurity and system operations. Be helpful, precise, and security-conscious.",
        description="System instructions for the AI"
    )
    force_mode: Optional[str] = Field(
        default=None,
        description="Force AI provider: 'groq' or 'ollama' (overrides auto-selection)"
    )
    session_id: Optional[str] = Field(
        default=None,
        description="Session ID for chat history tracking (auto-generated if not provided)"
    )
    save_to_db: bool = Field(
        default=True,
        description="Whether to save messages to MongoDB"
    )


class ChatResponse(BaseModel):
    """Response from the chat endpoint."""
    response: str = Field(..., description="The AI's response")
    model: str = Field(..., description="Which model generated the response")
    provider: str = Field(..., description="AI provider used: 'groq' or 'ollama'")
    done: bool = Field(default=True, description="Whether the response is complete")
    response_time: Optional[float] = Field(None, description="Response time in seconds")
    session_id: str = Field(..., description="Session ID for this conversation")


# ============================================================================
# 📍 ENDPOINTS
# ============================================================================

@router.post("/chat", response_model=ChatResponse)
async def chat_with_ai(request: ChatRequest):
    """
    💬 Chat with the AI (Groq Primary + Ollama Fallback)
    
    Automatically uses the fastest available AI:
    - 🚀 Groq API (if online) - Lightning fast, free tier
    - 🔄 Ollama (if offline) - Slower but works without internet
    
    Example request:
    ```json
    {
        "message": "What are common cybersecurity threats?",
        "force_mode": "groq"  // optional: "groq" or "ollama"
    }
    ```
    """
    import time
    start_time = time.time()
    
    # Generate session ID if not provided
    session_id = request.session_id or str(uuid.uuid4())
    
    # Save user message to MongoDB
    if request.save_to_db:
        await save_chat_message(
            message=request.message,
            role="user",
            session_id=session_id
        )
    
    # Build messages array (compatible with both Groq and Ollama)
    messages = []
    
    if request.system_prompt:
        messages.append({"role": "system", "content": request.system_prompt})
    
    for msg in request.conversation_history or []:
        messages.append({"role": msg.role, "content": msg.content})
    
    messages.append({"role": "user", "content": request.message})
    
    # Determine which AI provider to use
    use_groq = False
    use_ollama = False
    
    if request.force_mode == "groq":
        use_groq = True
    elif request.force_mode == "ollama":
        use_ollama = True
    elif AI_MODE == "groq":
        use_groq = True
    elif AI_MODE == "ollama":
        use_ollama = True
    else:  # auto mode
        use_groq = bool(groq_client)  # Try Groq if API key is available
    
    # ========================================================================
    # 🚀 TRY GROQ FIRST (Fast & Free)
    # ========================================================================
    if use_groq and groq_client:
        try:
            model = request.model or PRIMARY_MODEL
            
            completion = groq_client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=0.7,
                max_tokens=2048,
            )
            
            response_time = time.time() - start_time
            ai_response = completion.choices[0].message.content
            
            # Save AI response to MongoDB
            if request.save_to_db:
                await save_chat_message(
                    message=ai_response,
                    role="assistant",
                    session_id=session_id,
                    model=model,
                    provider="groq",
                    response_time=response_time
                )
            
            return ChatResponse(
                response=ai_response,
                model=model,
                provider="groq",
                done=True,
                response_time=round(response_time, 2),
                session_id=session_id
            )
            
        except GroqError as e:
            # Groq failed, fall back to Ollama if not forced
            if request.force_mode == "groq":
                raise HTTPException(
                    status_code=503,
                    detail=f"Groq API error: {str(e)}"
                )
            # Auto-fallback to Ollama
            use_ollama = True
        except Exception as e:
            if request.force_mode == "groq":
                raise HTTPException(
                    status_code=500,
                    detail=f"Unexpected Groq error: {str(e)}"
                )
            use_ollama = True
    
    # ========================================================================
    # 🔄 FALLBACK TO OLLAMA (Offline Mode)
    # ========================================================================
    if use_ollama or not groq_client:
        try:
            model = request.model or FALLBACK_MODEL
            
            async with httpx.AsyncClient(timeout=120.0) as client:
                response = await client.post(
                    f"{OLLAMA_HOST}/api/chat",
                    json={
                        "model": model,
                        "messages": messages,
                        "stream": False
                    }
                )
                
                if response.status_code != 200:
                    raise HTTPException(
                        status_code=response.status_code,
                        detail=f"Ollama error: {response.text}"
                    )
                
                data = response.json()
                response_time = time.time() - start_time
                ai_response = data["message"]["content"]
                
                # Save AI response to MongoDB
                if request.save_to_db:
                    await save_chat_message(
                        message=ai_response,
                        role="assistant",
                        session_id=session_id,
                        model=model,
                        provider="ollama",
                        response_time=response_time
                    )
                
                return ChatResponse(
                    response=ai_response,
                    model=model,
                    provider="ollama",
                    done=data.get("done", True),
                    response_time=round(response_time, 2),
                    session_id=session_id
                )
                
        except httpx.ConnectError:
            raise HTTPException(
                status_code=503,
                detail="❌ No AI available: Groq is offline and Ollama is not running. Please check your internet connection or start Ollama."
            )
        except httpx.TimeoutException:
            raise HTTPException(
                status_code=504,
                detail="Ollama timeout. Try a shorter message or use Groq (requires internet)."
            )
    
    # If we get here, no AI provider was available
    raise HTTPException(
        status_code=503,
        detail="No AI provider configured. Please set GROQ_API_KEY or start Ollama."
    )


@router.get("/models")
async def list_models():
    """
    📋 List available AI models (Groq + Ollama)
    
    Returns models from both providers:
    - Groq: Cloud models (fast, requires internet)
    - Ollama: Local models (offline capable)
    """
    result = {
        "groq_models": [],
        "ollama_models": [],
        "recommended": PRIMARY_MODEL,
        "providers": {}
    }
    
    # Groq models (if API key is available)
    if groq_client:
        result["groq_models"] = [
            {
                "name": "llama3-70b-8192",
                "provider": "groq",
                "context": "8K tokens",
                "speed": "⚡ Lightning Fast",
                "recommended": True
            },
            {
                "name": "llama3-8b-8192",
                "provider": "groq",
                "context": "8K tokens",
                "speed": "⚡ Very Fast"
            },
            {
                "name": "mixtral-8x7b-32768",
                "provider": "groq",
                "context": "32K tokens",
                "speed": "⚡ Fast"
            },
            {
                "name": "gemma-7b-it",
                "provider": "groq",
                "context": "8K tokens",
                "speed": "⚡ Very Fast"
            }
        ]
        result["providers"]["groq"] = "✅ Available (Primary)"
    else:
        result["providers"]["groq"] = "❌ Not configured (add GROQ_API_KEY to .env)"
    
    # Ollama models (if running)
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.get(f"{OLLAMA_HOST}/api/tags")
            
            if response.status_code == 200:
                data = response.json()
                for model in data.get("models", []):
                    result["ollama_models"].append({
                        "name": model["name"],
                        "provider": "ollama",
                        "size": model.get("size", "unknown"),
                        "modified": model.get("modified_at", "unknown"),
                        "speed": "🐌 Slow (Offline capable)"
                    })
                result["providers"]["ollama"] = "✅ Running (Fallback)"
            else:
                result["providers"]["ollama"] = "⚠️ Unhealthy"
    except httpx.ConnectError:
        result["providers"]["ollama"] = "❌ Not running (Optional for offline mode)"
    
    result["total_count"] = len(result["groq_models"]) + len(result["ollama_models"])
    
    return result


@router.post("/models/pull")
async def pull_model(model_name: str):
    """
    ⬇️ Pull/download a new AI model
    
    Downloads a model from the Ollama library.
    This can take several minutes depending on model size.
    
    Popular models:
    - llama3 (8B parameters, good balance)
    - mistral (7B parameters, fast)
    - codellama (for code tasks)
    - phi (2.7B parameters, very fast, good for low-memory)
    """
    try:
        async with httpx.AsyncClient(timeout=600.0) as client:  # 10 min timeout
            response = await client.post(
                f"{OLLAMA_HOST}/api/pull",
                json={"name": model_name, "stream": False}
            )
            
            if response.status_code != 200:
                raise HTTPException(
                    status_code=response.status_code,
                    detail=f"Failed to pull model: {response.text}"
                )
            
            return {
                "status": "success",
                "message": f"Model '{model_name}' pulled successfully",
                "model": model_name
            }
            
    except httpx.TimeoutException:
        raise HTTPException(
            status_code=504,
            detail="Download timed out. Large models can take a while - try pulling via CLI instead."
        )


# ============================================================================
# 💾 CHAT HISTORY ENDPOINTS
# ============================================================================

@router.get("/chat/history/{session_id}")
async def get_session_history(session_id: str, limit: int = 50, skip: int = 0):
    """
    📜 Get chat history for a specific session
    
    Retrieves all messages in a conversation session.
    """
    messages = await get_chat_history(session_id, limit, skip)
    return {
        "session_id": session_id,
        "messages": messages,
        "count": len(messages)
    }


@router.get("/chat/sessions")
async def list_sessions(user_id: str = "default_user", limit: int = 10):
    """
    📋 List recent chat sessions
    
    Shows your recent conversations.
    """
    sessions = await get_recent_sessions(user_id, limit)
    return {
        "sessions": sessions,
        "count": len(sessions)
    }


@router.get("/chat/stats")
async def get_statistics(user_id: str = "default_user"):
    """
    📊 Get chat statistics
    
    Shows your usage stats and averages.
    """
    stats = await get_chat_stats(user_id)
    return stats


@router.delete("/chat/session/{session_id}")
async def delete_chat_session(session_id: str):
    """
    🗑️ Delete a chat session
    
    Removes all messages in a session permanently.
    """
    deleted = await delete_session(session_id)
    if deleted:
        return {"status": "success", "message": f"Session {session_id} deleted"}
    else:
        raise HTTPException(status_code=404, detail="Session not found or already deleted")

