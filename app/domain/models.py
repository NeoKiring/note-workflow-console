from datetime import UTC, datetime
from typing import Any

from pydantic import BaseModel, Field

from app.domain.enums import (
    ArtifactStatus,
    ArtifactType,
    ModelProvider,
    Severity,
    WorkflowStage,
)


class ArtifactRecord(BaseModel):
    artifact_id: str
    artifact_type: ArtifactType
    version: int = 1
    status: ArtifactStatus = ArtifactStatus.DRAFT
    case_id: str | None = None
    project_id: str | None = None
    stage: WorkflowStage
    owner: ModelProvider
    payload: dict[str, Any] = Field(default_factory=dict)
    linked_artifact_ids: list[str] = Field(default_factory=list)
    summary: str | None = None
    body: str | None = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class ArticleCase(BaseModel):
    project_id: str
    case_id: str
    title: str
    theme: str
    current_stage: WorkflowStage = WorkflowStage.STRATEGY_POLICY
    completed_stages: list[WorkflowStage] = Field(default_factory=list)
    artifacts: list[ArtifactRecord] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class Project(BaseModel):
    project_id: str
    title: str
    description: str = ""
    case_ids: list[str] = Field(default_factory=list)


class PromptPackage(BaseModel):
    stage: WorkflowStage
    target_model: ModelProvider
    required_artifacts: list[ArtifactType]
    optional_artifacts: list[ArtifactType]
    missing_required_artifacts: list[ArtifactType] = Field(default_factory=list)
    instructions_markdown: str
    included_artifact_ids: list[str] = Field(default_factory=list)
    case_id: str | None = None
    project_id: str | None = None


class ReviewDecision(BaseModel):
    severity: Severity
    findings: list[str]
    required_actions: list[str]
