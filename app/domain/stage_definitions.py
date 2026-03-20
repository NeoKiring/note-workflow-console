"""Stage definitions: the single source of truth for workflow stage metadata.

Each StageDefinition maps a WorkflowStage to its owner, inputs, outputs,
completion criteria, and valid transitions.  This module is consumed by
validators, prompt-package generation, and UI next-step suggestions.

Reference docs (authoritative):
  - docs/workflows/workflow_master.md
  - docs/workflows/stage_matrix.md
"""

from __future__ import annotations

from pydantic import BaseModel, Field

from app.domain.enums import ArtifactType, ModelProvider, WorkflowStage


class StageDefinition(BaseModel):
    """Immutable definition of a single workflow stage."""

    stage: WorkflowStage
    owner: ModelProvider
    description: str = ""

    # --- inputs ---
    required_inputs: list[ArtifactType] = Field(default_factory=list)
    optional_inputs: list[ArtifactType] = Field(default_factory=list)

    # --- outputs ---
    outputs: list[ArtifactType] = Field(default_factory=list)

    # Subset of *outputs* whose presence marks the stage as "complete".
    # When empty, ALL outputs are required for completion.
    completion_artifacts: list[ArtifactType] = Field(default_factory=list)

    # --- transitions ---
    next_stages: list[WorkflowStage] = Field(default_factory=list)

    # True for stages that may be skipped without breaking the workflow
    # (e.g. insight_enrichment, conclusion_enhancement).
    optional: bool = False

    # ---- helpers (computed, not stored) ----

    @property
    def all_inputs(self) -> list[ArtifactType]:
        """Union of required and optional inputs (order preserved)."""
        return self.required_inputs + self.optional_inputs

    @property
    def effective_completion_artifacts(self) -> list[ArtifactType]:
        """Artifacts that must exist to consider this stage complete.

        If *completion_artifacts* is explicitly set, use that.
        Otherwise fall back to the full *outputs* list.
        """
        return self.completion_artifacts if self.completion_artifacts else self.outputs


# ---------------------------------------------------------------------------
# Standard stage registry
# ---------------------------------------------------------------------------

STAGE_DEFINITIONS: dict[WorkflowStage, StageDefinition] = {
    # ------------------------------------------------------------------
    # 1. strategy_policy
    # ------------------------------------------------------------------
    WorkflowStage.STRATEGY_POLICY: StageDefinition(
        stage=WorkflowStage.STRATEGY_POLICY,
        owner=ModelProvider.CHATGPT,
        description="Define free/paid policy, series positioning, and strategic handoff.",
        outputs=[
            ArtifactType.FREE_PAID_POLICY,
            ArtifactType.SERIES_MAP,
            ArtifactType.STRATEGIC_HANDOFF_NOTE,
        ],
        completion_artifacts=[
            ArtifactType.FREE_PAID_POLICY,
            ArtifactType.SERIES_MAP,
            ArtifactType.STRATEGIC_HANDOFF_NOTE,
        ],
        next_stages=[WorkflowStage.ARTICLE_SPEC_DEFINITION],
    ),
    # ------------------------------------------------------------------
    # 2. article_spec_definition
    # ------------------------------------------------------------------
    WorkflowStage.ARTICLE_SPEC_DEFINITION: StageDefinition(
        stage=WorkflowStage.ARTICLE_SPEC_DEFINITION,
        owner=ModelProvider.CHATGPT,
        description="Define article specification and project control note.",
        optional_inputs=[
            ArtifactType.FREE_PAID_POLICY,
            ArtifactType.SERIES_MAP,
            ArtifactType.EYECATCH_BRIEF,
        ],
        outputs=[ArtifactType.ARTICLE_SPEC, ArtifactType.PROJECT_CONTROL_NOTE],
        completion_artifacts=[ArtifactType.ARTICLE_SPEC],
        next_stages=[WorkflowStage.ISSUE_DISCOVERY],
    ),
    # ------------------------------------------------------------------
    # 3. issue_discovery
    # ------------------------------------------------------------------
    WorkflowStage.ISSUE_DISCOVERY: StageDefinition(
        stage=WorkflowStage.ISSUE_DISCOVERY,
        owner=ModelProvider.CLAUDE,
        description="Explore issues, build outline, and identify research gaps.",
        required_inputs=[ArtifactType.ARTICLE_SPEC],
        optional_inputs=[
            ArtifactType.PROJECT_CONTROL_NOTE,
            ArtifactType.FREE_PAID_POLICY,
            ArtifactType.SERIES_MAP,
        ],
        outputs=[
            ArtifactType.ISSUE_MAP,
            ArtifactType.OUTLINE_PLAN,
            ArtifactType.RESEARCH_GAP_NOTE,
        ],
        completion_artifacts=[ArtifactType.ISSUE_MAP, ArtifactType.OUTLINE_PLAN],
        next_stages=[WorkflowStage.CLAIM_AUDIT],
    ),
    # ------------------------------------------------------------------
    # 4. claim_audit
    # ------------------------------------------------------------------
    WorkflowStage.CLAIM_AUDIT: StageDefinition(
        stage=WorkflowStage.CLAIM_AUDIT,
        owner=ModelProvider.CHATGPT,
        description="Audit claims, assess risks, and prepare handoff notes.",
        required_inputs=[
            ArtifactType.ARTICLE_SPEC,
            ArtifactType.ISSUE_MAP,
            ArtifactType.OUTLINE_PLAN,
        ],
        optional_inputs=[ArtifactType.RESEARCH_GAP_NOTE],
        outputs=[
            ArtifactType.CLAIM_LEDGER,
            ArtifactType.RISK_REGISTER,
            ArtifactType.HANDOFF_NOTE,
        ],
        completion_artifacts=[ArtifactType.CLAIM_LEDGER],
        next_stages=[WorkflowStage.INSIGHT_ENRICHMENT, WorkflowStage.DRAFTING],
    ),
    # ------------------------------------------------------------------
    # 5. insight_enrichment (optional)
    # ------------------------------------------------------------------
    WorkflowStage.INSIGHT_ENRICHMENT: StageDefinition(
        stage=WorkflowStage.INSIGHT_ENRICHMENT,
        owner=ModelProvider.GEMINI,
        description="Add unique perspectives, differentiation, and eyecatch brief.",
        required_inputs=[
            ArtifactType.ARTICLE_SPEC,
            ArtifactType.ISSUE_MAP,
            ArtifactType.CLAIM_LEDGER,
            ArtifactType.HANDOFF_NOTE,
        ],
        optional_inputs=[
            ArtifactType.FREE_PAID_POLICY,
            ArtifactType.SERIES_MAP,
            ArtifactType.REVIEW_REPORT,
        ],
        outputs=[
            ArtifactType.INSIGHT_MEMO,
            ArtifactType.DIFFERENTIATION_NOTE,
            ArtifactType.EYECATCH_BRIEF,
        ],
        next_stages=[WorkflowStage.DRAFTING],
        optional=True,
    ),
    # ------------------------------------------------------------------
    # 6. drafting
    # ------------------------------------------------------------------
    WorkflowStage.DRAFTING: StageDefinition(
        stage=WorkflowStage.DRAFTING,
        owner=ModelProvider.CLAUDE,
        description="Integrate artifacts and write the draft article.",
        required_inputs=[
            ArtifactType.ARTICLE_SPEC,
            ArtifactType.ISSUE_MAP,
            ArtifactType.OUTLINE_PLAN,
            ArtifactType.CLAIM_LEDGER,
            ArtifactType.HANDOFF_NOTE,
        ],
        optional_inputs=[
            ArtifactType.INSIGHT_MEMO,
            ArtifactType.DIFFERENTIATION_NOTE,
            ArtifactType.FREE_PAID_POLICY,
            ArtifactType.SERIES_MAP,
            ArtifactType.EYECATCH_BRIEF,
            ArtifactType.REVIEW_REPORT,
        ],
        outputs=[ArtifactType.DRAFT_ARTICLE, ArtifactType.REVISION_LOG],
        completion_artifacts=[ArtifactType.DRAFT_ARTICLE],
        next_stages=[WorkflowStage.PRE_PUBLISH_REVIEW],
    ),
    # ------------------------------------------------------------------
    # 7. pre_publish_review
    # ------------------------------------------------------------------
    WorkflowStage.PRE_PUBLISH_REVIEW: StageDefinition(
        stage=WorkflowStage.PRE_PUBLISH_REVIEW,
        owner=ModelProvider.CHATGPT,
        description="Pre-publication review for safety, structure, and reader value.",
        required_inputs=[
            ArtifactType.ARTICLE_SPEC,
            ArtifactType.DRAFT_ARTICLE,
            ArtifactType.CLAIM_LEDGER,
        ],
        optional_inputs=[
            ArtifactType.SERIES_MAP,
            ArtifactType.EYECATCH_BRIEF,
            ArtifactType.CONCLUSION_ENHANCEMENT_NOTE,
        ],
        outputs=[ArtifactType.REVIEW_REPORT, ArtifactType.PUBLICATION_DECISION],
        completion_artifacts=[ArtifactType.REVIEW_REPORT],
        next_stages=[
            WorkflowStage.DRAFTING,
            WorkflowStage.ISSUE_DISCOVERY,
            WorkflowStage.CLAIM_AUDIT,
            WorkflowStage.CONCLUSION_ENHANCEMENT,
            WorkflowStage.PUBLISH_READY,
        ],
    ),
    # ------------------------------------------------------------------
    # 8. conclusion_enhancement (optional)
    # ------------------------------------------------------------------
    WorkflowStage.CONCLUSION_ENHANCEMENT: StageDefinition(
        stage=WorkflowStage.CONCLUSION_ENHANCEMENT,
        owner=ModelProvider.GEMINI,
        description="Optionally strengthen conclusion and post-reading value.",
        required_inputs=[
            ArtifactType.ARTICLE_SPEC,
            ArtifactType.DRAFT_ARTICLE,
            ArtifactType.CLAIM_LEDGER,
        ],
        optional_inputs=[ArtifactType.SERIES_MAP, ArtifactType.REVIEW_REPORT],
        outputs=[ArtifactType.CONCLUSION_ENHANCEMENT_NOTE],
        next_stages=[WorkflowStage.PRE_PUBLISH_REVIEW, WorkflowStage.PUBLISH_READY],
        optional=True,
    ),
    # ------------------------------------------------------------------
    # 9. publish_ready
    # ------------------------------------------------------------------
    WorkflowStage.PUBLISH_READY: StageDefinition(
        stage=WorkflowStage.PUBLISH_READY,
        owner=ModelProvider.HUMAN,
        description="Final human approval and export.",
        required_inputs=[ArtifactType.PUBLICATION_DECISION],
        outputs=[],
        next_stages=[],
    ),
}


# ---------------------------------------------------------------------------
# Query helpers
# ---------------------------------------------------------------------------

def get_definition(stage: WorkflowStage) -> StageDefinition:
    """Return the StageDefinition for *stage*, or raise KeyError."""
    return STAGE_DEFINITIONS[stage]


def get_all_definitions() -> list[StageDefinition]:
    """Return all stage definitions in standard flow order."""
    return list(STAGE_DEFINITIONS.values())


# The canonical order of stages in the standard linear workflow.
STANDARD_FLOW_ORDER: list[WorkflowStage] = [
    WorkflowStage.STRATEGY_POLICY,
    WorkflowStage.ARTICLE_SPEC_DEFINITION,
    WorkflowStage.ISSUE_DISCOVERY,
    WorkflowStage.CLAIM_AUDIT,
    WorkflowStage.INSIGHT_ENRICHMENT,
    WorkflowStage.DRAFTING,
    WorkflowStage.PRE_PUBLISH_REVIEW,
    WorkflowStage.CONCLUSION_ENHANCEMENT,
    WorkflowStage.PUBLISH_READY,
]


def get_optional_stages() -> list[WorkflowStage]:
    """Return stages marked as optional."""
    return [s.stage for s in STAGE_DEFINITIONS.values() if s.optional]


def get_stage_for_artifact_output(artifact_type: ArtifactType) -> WorkflowStage | None:
    """Return the stage that produces *artifact_type*, or None."""
    for defn in STAGE_DEFINITIONS.values():
        if artifact_type in defn.outputs:
            return defn.stage
    return None
