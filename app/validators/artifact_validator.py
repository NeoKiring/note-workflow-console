from collections.abc import Mapping
from typing import Any

from pydantic import ValidationError

from app.domain.artifact_schemas import ARTIFACT_PAYLOAD_MODELS
from app.domain.enums import ArtifactType


def _is_missing_value(value: Any) -> bool:
    return value in (None, "", [], {})


def validate_artifact_payload(artifact_type: ArtifactType, payload: Mapping[str, Any]) -> list[str]:
    schema = ARTIFACT_PAYLOAD_MODELS.get(artifact_type)
    if schema is None:
        return []

    missing: list[str] = []
    for field_name, field_info in schema.model_fields.items():
        if field_info.is_required() and _is_missing_value(payload.get(field_name)):
            missing.append(field_name)
    return missing


def validate_artifact_payload_schema(
    artifact_type: ArtifactType, payload: Mapping[str, Any]
) -> list[str]:
    schema = ARTIFACT_PAYLOAD_MODELS.get(artifact_type)
    if schema is None:
        return []

    try:
        schema.model_validate(dict(payload))
    except ValidationError as exc:
        return [".".join(str(part) for part in error["loc"]) or "payload" for error in exc.errors()]
    return []
