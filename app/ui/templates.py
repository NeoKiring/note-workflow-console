from pathlib import Path

from fastapi import Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

templates = Jinja2Templates(directory=str(Path("app/ui/templates")))

def render_template(template_name: str, request: Request, context: dict) -> HTMLResponse:
    payload = {"request": request, **context}
    return templates.TemplateResponse(template_name, payload)
