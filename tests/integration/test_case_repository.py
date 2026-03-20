from app.repositories.case_repository import CaseRepository

def test_sample_project_can_be_loaded() -> None:
    repository = CaseRepository(content_root="content/projects")
    projects = repository.list_projects()
    assert projects
    case = repository.get_case("sample-project", "sample-article-001")
    assert case.case_id == "sample-article-001"
