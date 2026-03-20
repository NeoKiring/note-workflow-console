from app.domain.enums import ArtifactType
from app.validators.artifact_validator import validate_artifact_payload

def test_article_spec_requires_core_fields() -> None:
    payload = {"title_working": "x", "theme": "x"}
    missing = validate_artifact_payload(ArtifactType.ARTICLE_SPEC, payload)
    assert "purpose" in missing
    assert "audience" in missing
    assert "article_type" in missing
    assert "value_goal" in missing
