from fastapi import APIRouter

from app.api.routes import health, projects

router = APIRouter()
router.include_router(health.router, tags=["health"])
router.include_router(projects.router, prefix="/projects", tags=["projects"])
