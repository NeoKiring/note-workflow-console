from app.domain.enums import ArtifactStatus, ArtifactType, ModelProvider, WorkflowStage
from app.domain.models import ArticleCase, ArtifactRecord
from app.services.prompt_package_service import PromptPackageService

def test_prompt_package_marks_missing_required_artifacts() -> None:
    case = ArticleCase(
        project_id="p1",
        case_id="c1",
        title="sample",
        theme="sample",
        current_stage=WorkflowStage.DRAFTING,
        artifacts=[
            ArtifactRecord(
                artifact_id="article-spec-v1",
                artifact_type=ArtifactType.ARTICLE_SPEC,
                stage=WorkflowStage.ARTICLE_SPEC_DEFINITION,
                owner=ModelProvider.CHATGPT,
                status=ArtifactStatus.APPROVED,
                payload={"title_working": "x", "theme": "y", "purpose": "z", "audience": "a", "article_type": "how-to", "value_goal": "goal"},
            ),
        ],
    )

    package = PromptPackageService().build_for_case(case)
    assert ArtifactType.ISSUE_MAP in package.missing_required_artifacts
    assert ArtifactType.CLAIM_LEDGER in package.missing_required_artifacts
