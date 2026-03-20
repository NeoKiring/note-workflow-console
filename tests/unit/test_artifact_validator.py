from app.domain.enums import ArtifactType
from app.validators.artifact_validator import (
    validate_artifact_payload,
    validate_artifact_payload_schema,
)


def test_article_spec_requires_core_fields() -> None:
    payload = {"title_working": "x", "theme": "x"}
    missing = validate_artifact_payload(ArtifactType.ARTICLE_SPEC, payload)
    assert missing == ["purpose", "audience", "article_type", "value_goal"]


def test_issue_map_requires_link_and_entries() -> None:
    payload = {"linked_article_spec_id": "article-spec-v1", "entries": []}
    missing = validate_artifact_payload(ArtifactType.ISSUE_MAP, payload)
    assert missing == ["entries"]


def test_outline_plan_requires_outline_and_title_candidates() -> None:
    payload = {"outline": [], "title_candidates": []}
    missing = validate_artifact_payload(ArtifactType.OUTLINE_PLAN, payload)
    assert missing == ["outline", "title_candidates"]


def test_claim_ledger_requires_claims_and_summary() -> None:
    payload = {"claims": []}
    missing = validate_artifact_payload(ArtifactType.CLAIM_LEDGER, payload)
    assert missing == ["claims", "assertability_summary"]


def test_draft_article_requires_title_candidates_and_body() -> None:
    payload = {"title_candidates": [], "draft_body": ""}
    missing = validate_artifact_payload(ArtifactType.DRAFT_ARTICLE, payload)
    assert missing == ["title_candidates", "draft_body"]


def test_review_report_requires_severity_findings_and_required_actions() -> None:
    payload = {"severity": "", "findings": [], "required_actions": []}
    missing = validate_artifact_payload(ArtifactType.REVIEW_REPORT, payload)
    assert missing == ["severity", "findings", "required_actions"]


def test_schema_validator_detects_invalid_list_shape() -> None:
    payload = {"claims": "not-a-list", "assertability_summary": "needs sources"}
    errors = validate_artifact_payload_schema(ArtifactType.CLAIM_LEDGER, payload)
    assert errors == ["claims"]


def test_schema_validator_rejects_invalid_review_report_severity() -> None:
    payload = {
        "severity": "Z",
        "findings": ["comparative claim needs evidence"],
        "required_actions": ["add source or soften wording"],
    }
    errors = validate_artifact_payload_schema(ArtifactType.REVIEW_REPORT, payload)
    assert errors == ["severity"]


def test_schema_validator_accepts_valid_review_report_payload() -> None:
    payload = {
        "severity": "C",
        "findings": ["comparative claim needs evidence"],
        "required_actions": ["add source or soften wording"],
    }
    errors = validate_artifact_payload_schema(ArtifactType.REVIEW_REPORT, payload)
    assert errors == []
