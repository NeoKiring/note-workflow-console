from app.domain.models import ArticleCase
from app.domain.stage_definitions import STAGE_DEFINITIONS

def missing_inputs_for_stage(case: ArticleCase) -> list[str]:
    definition = STAGE_DEFINITIONS[case.current_stage]
    available_types = {artifact.artifact_type for artifact in case.artifacts}
    return [artifact_type.value for artifact_type in definition.required_inputs if artifact_type not in available_types]
