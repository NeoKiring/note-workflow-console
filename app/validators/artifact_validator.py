from app.domain.enums import ArtifactType

REQUIRED_FIELDS: dict[ArtifactType, tuple[str, ...]] = {
    ArtifactType.ARTICLE_SPEC: ("title_working", "theme", "purpose", "audience", "article_type", "value_goal"),
    ArtifactType.ISSUE_MAP: ("linked_article_spec_id", "entries"),
    ArtifactType.OUTLINE_PLAN: ("outline", "title_candidates"),
    ArtifactType.CLAIM_LEDGER: ("claims", "assertability_summary"),
    ArtifactType.DRAFT_ARTICLE: ("title_candidates", "draft_body"),
    ArtifactType.REVIEW_REPORT: ("severity", "findings", "required_actions"),
}

def validate_artifact_payload(artifact_type: ArtifactType, payload: dict) -> list[str]:
    missing = []
    for key in REQUIRED_FIELDS.get(artifact_type, ()):
        if key not in payload or payload[key] in (None, "", [], {}):
            missing.append(key)
    return missing
