import json
from pathlib import Path

from app.domain.enums import ArtifactStatus, ArtifactType, ModelProvider, WorkflowStage
from app.domain.models import ArticleCase, ArtifactRecord, Project

class CaseRepository:
    def __init__(self, content_root: str = "content/projects") -> None:
        self.content_root = Path(content_root)

    def list_projects(self) -> list[Project]:
        projects: list[Project] = []
        if not self.content_root.exists():
            return projects

        for project_dir in sorted(self.content_root.iterdir()):
            if not project_dir.is_dir():
                continue
            metadata_file = project_dir / "project.json"
            if metadata_file.exists():
                data = json.loads(metadata_file.read_text(encoding="utf-8"))
                projects.append(Project(**data))
        return projects

    def get_case(self, project_id: str, case_id: str) -> ArticleCase:
        case_dir = self.content_root / project_id / case_id
        metadata_file = case_dir / "case.json"
        if metadata_file.exists():
            data = json.loads(metadata_file.read_text(encoding="utf-8"))
            data["artifacts"] = [ArtifactRecord(**item) for item in data.get("artifacts", [])]
            return ArticleCase(**data)

        # Fallback sample case for bootstrapping
        return ArticleCase(
            project_id=project_id,
            case_id=case_id,
            title="Sample Case",
            theme="Sample Theme",
            current_stage=WorkflowStage.ISSUE_DISCOVERY,
            artifacts=[
                ArtifactRecord(
                    artifact_id="artifact-article-spec-v1",
                    artifact_type=ArtifactType.ARTICLE_SPEC,
                    stage=WorkflowStage.ARTICLE_SPEC_DEFINITION,
                    owner=ModelProvider.CHATGPT,
                    status=ArtifactStatus.APPROVED,
                    payload={
                        "title_working": "Sample title",
                        "theme": "note workflow orchestration",
                        "purpose": "Design the workflow console",
                        "audience": "AI-assisted note writers",
                        "article_type": "how-to",
                        "value_goal": "Reduce decision cost",
                    },
                ),
            ],
        )
