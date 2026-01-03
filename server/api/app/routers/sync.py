"""
============================================================================
🔄 Data Sync Router
============================================================================
These endpoints handle syncing data between devices using CouchDB.

How Offline-First Sync Works:
1. Each device (phone, laptop) has a local PouchDB database
2. When online, PouchDB syncs with CouchDB on the server
3. Conflicts are handled automatically
4. You can work offline - changes sync when you reconnect

This router provides endpoints to:
- Check sync status
- Trigger manual sync
- Get database info
============================================================================
"""

import os
import httpx
from typing import Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

router = APIRouter()

# CouchDB settings (from docker-compose.yml environment)
COUCHDB_HOST = os.getenv("COUCHDB_HOST", "http://localhost:5984")
COUCHDB_USER = os.getenv("COUCHDB_USER", "admin")
COUCHDB_PASSWORD = os.getenv("COUCHDB_PASSWORD", "orion_secret_2024")


# ============================================================================
# 📦 DATA MODELS
# ============================================================================

class DatabaseInfo(BaseModel):
    """Information about a CouchDB database."""
    name: str
    doc_count: int = Field(description="Number of documents")
    disk_size: int = Field(description="Database size in bytes")
    update_seq: str = Field(description="Current update sequence")


class SyncStatus(BaseModel):
    """Status of a sync operation."""
    status: str
    message: str
    last_sync: Optional[str] = None


class CreateDatabaseRequest(BaseModel):
    """Request to create a new database."""
    name: str = Field(..., description="Database name (lowercase, no spaces)")


# ============================================================================
# 📍 ENDPOINTS
# ============================================================================

@router.get("/sync/status")
async def get_sync_status():
    """
    📊 Get CouchDB server status
    
    Returns basic information about the CouchDB server
    and list of available databases.
    """
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            # Check server status
            response = await client.get(
                COUCHDB_HOST,
                auth=(COUCHDB_USER, COUCHDB_PASSWORD)
            )
            
            if response.status_code != 200:
                raise HTTPException(status_code=502, detail="Cannot connect to CouchDB")
            
            server_info = response.json()
            
            # Get list of databases
            db_response = await client.get(
                f"{COUCHDB_HOST}/_all_dbs",
                auth=(COUCHDB_USER, COUCHDB_PASSWORD)
            )
            
            databases = db_response.json() if db_response.status_code == 200 else []
            # Filter out system databases
            user_databases = [db for db in databases if not db.startswith("_")]
            
            return {
                "status": "connected",
                "couchdb_version": server_info.get("version"),
                "databases": user_databases,
                "sync_url": f"{COUCHDB_HOST}",
                "message": "Use this URL in your PouchDB client to sync"
            }
            
    except httpx.ConnectError:
        raise HTTPException(
            status_code=503,
            detail="Cannot connect to CouchDB service"
        )


@router.post("/sync/database")
async def create_database(request: CreateDatabaseRequest):
    """
    🗄️ Create a new database
    
    Creates a new database in CouchDB for syncing.
    Database names must be lowercase with no spaces.
    
    Common databases you might create:
    - orion_chats: Store conversation history
    - orion_notes: Store user notes
    - orion_tasks: Store to-do items
    """
    db_name = request.name.lower().replace(" ", "_")
    
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.put(
                f"{COUCHDB_HOST}/{db_name}",
                auth=(COUCHDB_USER, COUCHDB_PASSWORD)
            )
            
            if response.status_code == 201:
                return {
                    "status": "created",
                    "database": db_name,
                    "sync_url": f"{COUCHDB_HOST}/{db_name}",
                    "message": "Database created successfully"
                }
            elif response.status_code == 412:
                return {
                    "status": "exists",
                    "database": db_name,
                    "sync_url": f"{COUCHDB_HOST}/{db_name}",
                    "message": "Database already exists"
                }
            else:
                raise HTTPException(
                    status_code=response.status_code,
                    detail=f"Failed to create database: {response.text}"
                )
                
    except httpx.ConnectError:
        raise HTTPException(status_code=503, detail="Cannot connect to CouchDB")


@router.get("/sync/database/{db_name}")
async def get_database_info(db_name: str):
    """
    📋 Get database information
    
    Returns detailed info about a specific database.
    """
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(
                f"{COUCHDB_HOST}/{db_name}",
                auth=(COUCHDB_USER, COUCHDB_PASSWORD)
            )
            
            if response.status_code == 404:
                raise HTTPException(status_code=404, detail=f"Database '{db_name}' not found")
            
            if response.status_code != 200:
                raise HTTPException(status_code=502, detail="Cannot get database info")
            
            data = response.json()
            
            return DatabaseInfo(
                name=data["db_name"],
                doc_count=data["doc_count"],
                disk_size=data.get("sizes", {}).get("file", 0),
                update_seq=str(data["update_seq"])
            )
            
    except httpx.ConnectError:
        raise HTTPException(status_code=503, detail="Cannot connect to CouchDB")


@router.delete("/sync/database/{db_name}")
async def delete_database(db_name: str):
    """
    🗑️ Delete a database
    
    ⚠️ WARNING: This permanently deletes the database and all its data!
    """
    # Prevent deleting system databases
    if db_name.startswith("_"):
        raise HTTPException(status_code=403, detail="Cannot delete system databases")
    
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.delete(
                f"{COUCHDB_HOST}/{db_name}",
                auth=(COUCHDB_USER, COUCHDB_PASSWORD)
            )
            
            if response.status_code == 200:
                return {"status": "deleted", "database": db_name}
            elif response.status_code == 404:
                raise HTTPException(status_code=404, detail=f"Database '{db_name}' not found")
            else:
                raise HTTPException(
                    status_code=response.status_code,
                    detail=f"Failed to delete database: {response.text}"
                )
                
    except httpx.ConnectError:
        raise HTTPException(status_code=503, detail="Cannot connect to CouchDB")
