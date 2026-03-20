from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from app.services.case_service import CaseService
from app.ui.templates import render_template

router = APIRouter()
case_service = CaseService()

@router.get("/", response_class=HTMLResponse)
def project_list(request: Request) -> HTMLResponse:
    projects = case_service.list_projects()
    return render_template("projects/index.html", request=request, context={"projects": projects})

@router.get("/{project_id}/{case_id}", response_class=HTMLResponse)
def case_detail(project_id: str, case_id: str, request: Request) -> HTMLResponse:
    case = case_service.get_case(project_id=project_id, case_id=case_id)
    return render_template("cases/detail.html", request=request, context={"case": case})
