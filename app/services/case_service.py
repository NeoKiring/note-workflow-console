from app.domain.models import ArticleCase, Project
from app.repositories.case_repository import CaseRepository

class CaseService:
    def __init__(self) -> None:
        self.repository = CaseRepository()

    def list_projects(self) -> list[Project]:
        return self.repository.list_projects()

    def get_case(self, project_id: str, case_id: str) -> ArticleCase:
        return self.repository.get_case(project_id=project_id, case_id=case_id)
