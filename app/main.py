from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.api.router import router
from app.shared.config import get_settings

settings = get_settings()

app = FastAPI(title=settings.app_title, debug=settings.app_debug)
app.include_router(router)
app.mount("/static", StaticFiles(directory="app/ui/static"), name="static")
