from typing import Any

from pydantic import BaseModel, Field

from app.domain.enums import ArtifactType, Severity


class ArtifactPayloadSchema(BaseModel):
    """Base class for normalized artifact payloads stored in ArtifactRecord.payload."""


class ArticleSpecPayload(ArtifactPayloadSchema):
    title_working: str
    theme: str
    purpose: str
    audience: str
    article_type: str
    value_goal: str


class IssueMapPayload(ArtifactPayloadSchema):
    linked_article_spec_id: str
    entries: list[dict[str, Any]] = Field(min_length=1)


class OutlinePlanPayload(ArtifactPayloadSchema):
    outline: list[dict[str, Any]] = Field(min_length=1)
    title_candidates: list[str] = Field(min_length=1)


class ClaimLedgerPayload(ArtifactPayloadSchema):
    claims: list[dict[str, Any]] = Field(min_length=1)
    assertability_summary: str


class DraftArticlePayload(ArtifactPayloadSchema):
    title_candidates: list[str] = Field(min_length=1)
    draft_body: str


class ReviewReportPayload(ArtifactPayloadSchema):
    severity: Severity
    findings: list[str] = Field(min_length=1)
    required_actions: list[str] = Field(min_length=1)


ARTIFACT_PAYLOAD_MODELS: dict[ArtifactType, type[ArtifactPayloadSchema]] = {
    ArtifactType.ARTICLE_SPEC: ArticleSpecPayload,
    ArtifactType.ISSUE_MAP: IssueMapPayload,
    ArtifactType.OUTLINE_PLAN: OutlinePlanPayload,
    ArtifactType.CLAIM_LEDGER: ClaimLedgerPayload,
    ArtifactType.DRAFT_ARTICLE: DraftArticlePayload,
    ArtifactType.REVIEW_REPORT: ReviewReportPayload,
}
