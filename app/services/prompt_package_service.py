from app.domain.models import ArticleCase, PromptPackage
from app.domain.stage_definitions import STAGE_DEFINITIONS


class PromptPackageService:
    def build_for_case(self, case: ArticleCase) -> PromptPackage:
        definition = STAGE_DEFINITIONS[case.current_stage]
        available_types = {artifact.artifact_type for artifact in case.artifacts}
        missing = [
            artifact for artifact in definition.required_inputs if artifact not in available_types
        ]
        instructions = [
            f"# Prompt Package for {case.current_stage.value}",
            f"- target_model: {definition.owner.value}",
            "",
            "## Required Inputs",
        ]
        instructions.extend(
            [f"- {item.value}" for item in definition.required_inputs] or ["- none"]
        )
        instructions.extend(["", "## Optional Inputs"])
        instructions.extend(
            [f"- {item.value}" for item in definition.optional_inputs] or ["- none"]
        )

        return PromptPackage(
            stage=definition.stage,
            target_model=definition.owner,
            required_artifacts=definition.required_inputs,
            optional_artifacts=definition.optional_inputs,
            missing_required_artifacts=missing,
            instructions_markdown="\n".join(instructions),
            included_artifact_ids=[artifact.artifact_id for artifact in case.artifacts],
            case_id=case.case_id,
            project_id=case.project_id,
        )
