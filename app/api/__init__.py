"""
API module initialization.

Contains all API routes, authentication, and request/response schemas.
"""

from fastapi import APIRouter

router = APIRouter()

# Import and include sub-routers here
# from app.api.routes import agent, rag, memory, feedback

# Temporary placeholder route for testing
@router.get("/status")
async def api_status():
    """API status endpoint."""
    return {"status": "ok", "message": "API is running"}
