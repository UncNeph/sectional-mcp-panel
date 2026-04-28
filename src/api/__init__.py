"""
API routes initialization and registration.
"""
from fastapi import APIRouter

from src.api import panel, sections, servers, tasks

# Create main API router
api_router = APIRouter(prefix="/api/v1")

# Include all route modules
api_router.include_router(panel.router)
api_router.include_router(sections.router)
api_router.include_router(servers.router)
api_router.include_router(tasks.router)
