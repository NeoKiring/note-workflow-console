"""Stage validation: input-sufficiency checks and transition guards.

This module provides reusable functions that other layers (services, UI,
prompt-package generation) call to determine:

  1. Which required inputs are missing for a given stage?
  2. Which optional inputs are available / missing?
  3. Is a stage considered complete (required outputs present)?
  4. Can a case transition to a target stage?
  5. What are the suggested next stages for a case?

All logic derives from the canonical STAGE_DEFINITIONS registry.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from app.domain.enums import ArtifactType, WorkflowStage
from app.domain.models import ArticleCase
from app.domain.stage_definitions import STAGE_DEFINITIONS, StageDefinition

# ---------------------------------------------------------------------------
# Result types
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class StageReadiness:
    """Result of checking whether a case is ready for a stage."""

    stage: WorkflowStage
    ready: bool
    missing_required: list[ArtifactType] = field(default_factory=list)
    available_optional: list[ArtifactType] = field(default_factory=list)
    missing_optional: list[ArtifactType] = field(default_factory=list)


@dataclass(frozen=True)
class StageCompletionStatus:
    """Result of checking whether a stage's outputs are satisfied."""

    stage: WorkflowStage
    complete: bool
    present_outputs: list[ArtifactType] = field(default_factory=list)
    missing_outputs: list[ArtifactType] = field(default_factory=list)


@dataclass(frozen=True)
class TransitionCheck:
    """Result of checking whether a transition to *target* is valid."""

    current_stage: WorkflowStage
    target_stage: WorkflowStage
    allowed: bool
    reason: str = ""


# ---------------------------------------------------------------------------
# Core validation functions
# ---------------------------------------------------------------------------


def _available_artifact_types(case: ArticleCase) -> set[ArtifactType]:
    return {artifact.artifact_type for artifact in case.artifacts}


def missing_inputs_for_stage(case: ArticleCase) -> list[ArtifactType]:
    """Return required input ArtifactTypes that the case does not yet have.

    This is the primary "insufficiency detection" entry point.
    Returns an empty list when all required inputs are present.
    """
    definition = STAGE_DEFINITIONS[case.current_stage]
    available = _available_artifact_types(case)
    return [at for at in definition.required_inputs if at not in available]


def check_stage_readiness(
    case: ArticleCase,
    stage: WorkflowStage | None = None,
) -> StageReadiness:
    """Full readiness report for *stage* (defaults to case.current_stage).

    Returns a StageReadiness object detailing missing required inputs
    as well as which optional inputs are present or absent.
    """
    target = stage if stage is not None else case.current_stage
    definition = STAGE_DEFINITIONS[target]
    available = _available_artifact_types(case)

    missing_req = [at for at in definition.required_inputs if at not in available]
    avail_opt = [at for at in definition.optional_inputs if at in available]
    missing_opt = [at for at in definition.optional_inputs if at not in available]

    return StageReadiness(
        stage=target,
        ready=len(missing_req) == 0,
        missing_required=missing_req,
        available_optional=avail_opt,
        missing_optional=missing_opt,
    )


def check_stage_completion(
    case: ArticleCase,
    stage: WorkflowStage | None = None,
) -> StageCompletionStatus:
    """Check whether the required outputs of *stage* are present in the case.

    Uses *effective_completion_artifacts* so that stages with explicit
    completion_artifacts only require those (e.g. issue_discovery requires
    ISSUE_MAP + OUTLINE_PLAN but not necessarily RESEARCH_GAP_NOTE).
    """
    target = stage if stage is not None else case.current_stage
    definition = STAGE_DEFINITIONS[target]
    available = _available_artifact_types(case)
    required_outputs = definition.effective_completion_artifacts

    present = [at for at in required_outputs if at in available]
    missing = [at for at in required_outputs if at not in available]

    return StageCompletionStatus(
        stage=target,
        complete=len(missing) == 0,
        present_outputs=present,
        missing_outputs=missing,
    )


def can_transition_to(
    case: ArticleCase,
    target_stage: WorkflowStage,
) -> TransitionCheck:
    """Check whether transitioning from *case.current_stage* to *target_stage* is valid.

    Validates two things:
      1. *target_stage* is in the current stage's *next_stages* list.
      2. The *target_stage*'s required inputs are present in the case.
    """
    current = case.current_stage
    definition: StageDefinition = STAGE_DEFINITIONS[current]

    # Check that target is a valid successor
    if target_stage not in definition.next_stages:
        return TransitionCheck(
            current_stage=current,
            target_stage=target_stage,
            allowed=False,
            reason=(
                f"{target_stage.value} is not a valid successor of "
                f"{current.value}. Valid: "
                f"{[s.value for s in definition.next_stages]}"
            ),
        )

    # Check that target stage's required inputs are satisfied
    readiness = check_stage_readiness(case, stage=target_stage)
    if not readiness.ready:
        missing_names = [at.value for at in readiness.missing_required]
        return TransitionCheck(
            current_stage=current,
            target_stage=target_stage,
            allowed=False,
            reason=(
                f"Missing required inputs for {target_stage.value}: "
                f"{missing_names}"
            ),
        )

    return TransitionCheck(
        current_stage=current,
        target_stage=target_stage,
        allowed=True,
    )


def suggest_next_stages(case: ArticleCase) -> list[WorkflowStage]:
    """Return the subset of valid next stages whose required inputs are met.

    Stages are returned in the order they appear in *next_stages*.
    Optional stages whose required inputs are NOT met are excluded but do
    not block other suggestions.
    """
    definition = STAGE_DEFINITIONS[case.current_stage]
    available = _available_artifact_types(case)
    suggestions: list[WorkflowStage] = []

    for ns in definition.next_stages:
        ns_def = STAGE_DEFINITIONS[ns]
        missing = [at for at in ns_def.required_inputs if at not in available]
        if not missing:
            suggestions.append(ns)
        elif ns_def.optional:
            # Optional stage with missing inputs: silently skip in suggestions
            continue

    return suggestions
