"""
============================================================================
🍃 MongoDB Service - Database Manager
============================================================================
Handles all MongoDB operations for ORION:
- Chat message storage
- User profiles
- Session management
- Analytics/stats
============================================================================
"""

import os
from datetime import datetime
from typing import Optional, List, Dict, Any
from motor.motor_asyncio import AsyncIOMotorClient
from pymongo import ASCENDING, DESCENDING

# MongoDB Configuration
MONGODB_URI = os.getenv("MONGODB_URI")

# Fallback to individual components if MONGODB_URI not provided
if not MONGODB_URI:
    MONGODB_HOST = os.getenv("MONGODB_HOST", "localhost")
    MONGODB_PORT = int(os.getenv("MONGODB_PORT", "27017"))
    MONGODB_USER = os.getenv("MONGODB_USER", "admin")
    MONGODB_PASSWORD = os.getenv("MONGODB_PASSWORD", "orion2024")
    MONGODB_DATABASE = os.getenv("MONGODB_DATABASE", "orion")
    
    # Build connection URI
    MONGODB_URI = f"mongodb://{MONGODB_USER}:{MONGODB_PASSWORD}@{MONGODB_HOST}:{MONGODB_PORT}/{MONGODB_DATABASE}?authSource=admin"

# Global MongoDB client
mongodb_client: Optional[AsyncIOMotorClient] = None
db = None


# ============================================================================
# 🔌 CONNECTION MANAGEMENT
# ============================================================================

async def connect_mongodb():
    """Connect to MongoDB on startup."""
    global mongodb_client, db
    try:
        mongodb_client = AsyncIOMotorClient(MONGODB_URI)
        db = mongodb_client[MONGODB_DATABASE]
        
        # Test connection
        await mongodb_client.admin.command('ping')
        
        # Create indexes for better performance
        await setup_indexes()
        
        print(f"✅ MongoDB connected: {MONGODB_HOST}:{MONGODB_PORT}/{MONGODB_DATABASE}")
    except Exception as e:
        print(f"❌ MongoDB connection failed: {e}")
        mongodb_client = None
        db = None


async def close_mongodb():
    """Close MongoDB connection on shutdown."""
    global mongodb_client
    if mongodb_client:
        mongodb_client.close()
        print("🔌 MongoDB connection closed")


async def setup_indexes():
    """Create database indexes for optimal performance."""
    if db is None:
        return
    
    try:
        # Chat messages indexes
        await db.chat_messages.create_index([("timestamp", DESCENDING)])
        await db.chat_messages.create_index([("session_id", ASCENDING)])
        await db.chat_messages.create_index([("user_id", ASCENDING)])
        
        # Sessions indexes
        await db.sessions.create_index([("created_at", DESCENDING)])
        await db.sessions.create_index([("user_id", ASCENDING)])
        
        print("📊 MongoDB indexes created")
    except Exception as e:
        print(f"⚠️ Index creation warning: {e}")


# ============================================================================
# 💬 CHAT MESSAGE OPERATIONS
# ============================================================================

async def save_chat_message(
    message: str,
    role: str,
    session_id: str,
    model: Optional[str] = None,
    provider: Optional[str] = None,
    response_time: Optional[float] = None,
    user_id: str = "default_user"
) -> Dict[str, Any]:
    """
    Save a chat message to MongoDB.
    
    Args:
        message: The message content
        role: 'user' or 'assistant'
        session_id: Unique session identifier
        model: AI model used (if role=assistant)
        provider: AI provider (groq/ollama)
        response_time: Time taken to generate response
        user_id: User identifier
    
    Returns:
        The saved message document
    """
    if db is None:
        print("⚠️ MongoDB not connected, message not saved")
        return {}
    
    try:
        message_doc = {
            "message": message,
            "role": role,
            "session_id": session_id,
            "user_id": user_id,
            "timestamp": datetime.utcnow(),
            "model": model,
            "provider": provider,
            "response_time": response_time,
        }
        
        result = await db.chat_messages.insert_one(message_doc)
        message_doc["_id"] = str(result.inserted_id)
        
        return message_doc
    except Exception as e:
        print(f"❌ Failed to save message: {e}")
        return {}


async def get_chat_history(
    session_id: str,
    limit: int = 50,
    skip: int = 0
) -> List[Dict[str, Any]]:
    """
    Retrieve chat history for a session.
    
    Args:
        session_id: Session to retrieve
        limit: Maximum messages to return
        skip: Number of messages to skip (pagination)
    
    Returns:
        List of chat messages
    """
    if db is None:
        return []
    
    try:
        cursor = db.chat_messages.find(
            {"session_id": session_id}
        ).sort("timestamp", ASCENDING).skip(skip).limit(limit)
        
        messages = await cursor.to_list(length=limit)
        
        # Convert ObjectId to string
        for msg in messages:
            msg["_id"] = str(msg["_id"])
            msg["timestamp"] = msg["timestamp"].isoformat() if msg.get("timestamp") else None
        
        return messages
    except Exception as e:
        print(f"❌ Failed to retrieve history: {e}")
        return []


async def get_recent_sessions(user_id: str = "default_user", limit: int = 10) -> List[Dict[str, Any]]:
    """Get user's recent chat sessions."""
    if db is None:
        return []
    
    try:
        pipeline = [
            {"$match": {"user_id": user_id}},
            {"$sort": {"timestamp": -1}},
            {"$group": {
                "_id": "$session_id",
                "last_message": {"$first": "$message"},
                "last_timestamp": {"$first": "$timestamp"},
                "message_count": {"$sum": 1}
            }},
            {"$sort": {"last_timestamp": -1}},
            {"$limit": limit}
        ]
        
        sessions = await db.chat_messages.aggregate(pipeline).to_list(length=limit)
        
        # Format output
        for session in sessions:
            session["session_id"] = session.pop("_id")
            session["last_timestamp"] = session["last_timestamp"].isoformat()
        
        return sessions
    except Exception as e:
        print(f"❌ Failed to retrieve sessions: {e}")
        return []


# ============================================================================
# 📊 ANALYTICS
# ============================================================================

async def get_chat_stats(user_id: str = "default_user") -> Dict[str, Any]:
    """Get user's chat statistics."""
    if db is None:
        return {}
    
    try:
        total_messages = await db.chat_messages.count_documents({"user_id": user_id})
        
        # Average response time
        pipeline = [
            {"$match": {"user_id": user_id, "role": "assistant", "response_time": {"$exists": True}}},
            {"$group": {
                "_id": None,
                "avg_response_time": {"$avg": "$response_time"},
                "total_ai_messages": {"$sum": 1}
            }}
        ]
        
        stats_result = await db.chat_messages.aggregate(pipeline).to_list(length=1)
        
        stats = {
            "total_messages": total_messages,
            "total_ai_messages": stats_result[0]["total_ai_messages"] if stats_result else 0,
            "avg_response_time": round(stats_result[0]["avg_response_time"], 2) if stats_result else 0,
        }
        
        return stats
    except Exception as e:
        print(f"❌ Failed to get stats: {e}")
        return {}


async def delete_session(session_id: str) -> bool:
    """Delete all messages in a session."""
    if db is None:
        return False
    
    try:
        result = await db.chat_messages.delete_many({"session_id": session_id})
        return result.deleted_count > 0
    except Exception as e:
        print(f"❌ Failed to delete session: {e}")
        return False
