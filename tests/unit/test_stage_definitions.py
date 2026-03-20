"""Tests for app.domain.stage_definitions.

Ensures that the canonical stage registry is complete, internally consistent,
and aligned with docs/workflows/workflow_master.md + stage_matrix.md.
"""

from app.domain.enums import ArtifactType, ModelProvider, WorkflowStage
from app.domain.stage_definitions import (
    STAGE_DEFINITIONS,
    STANDARD_FLOW_ORDER,
    get_all_definitions,
    get_definition,
    get_optional_stages,
    get_stage_for_artifact_output,
)

# ---------------------------------------------------------------------------
# Registry completeness
# ---------------------------------------------------------------------------


class TestRegistryCompleteness:
    """Every WorkflowStage enum value must have a StageDefinition."""

    def test_all_stages_defined(self) -> None:
        for stage in WorkflowStage:
            assert stage in STAGE_DEFINITIONS, f"{stage.value} missing from STAGE_DEFINITIONS"

    def test_standard_flow_order_covers_all_stages(self) -> None:
        assert set(STANDARD_FLOW_ORDER) == set(WorkflowStage)

    def test_no_duplicate_stages_in_flow_order(self) -> None:
        assert len(STANDARD_FLOW_ORDER) == len(set(STANDARD_FLOW_ORDER))

    def test_get_all_definitions_returns_all(self) -> None:
        defs = get_all_definitions()
        assert len(defs) == len(WorkflowStage)

    def test_get_definition_known_stage(self) -> None:
        defn = get_definition(WorkflowStage.DRAFTING)
        assert defn.stage == WorkflowStage.DRAFTING


# ---------------------------------------------------------------------------
# Per-stage correctness (against docs/workflows/stage_matrix.md)
# ---------------------------------------------------------------------------


class TestStrategyPolicy:
    def test_owner(self) -> None:
        assert STAGE_DEFINITIONS[WorkflowStage.STRATEGY_POLICY].owner == ModelProvider.CHATGPT

    def test_no_required_inputs(self) -> None:
        assert STAGE_DEFINITIONS[WorkflowStage.STRATEGY_POLICY].required_inputs == []

    def test_outputs(self) -> None:
        outputs = STAGE_DEFINITIONS[WorkflowStage.STRATEGY_POLICY].outputs
        assert ArtifactType.FREE_PAID_POLICY in outputs
        assert ArtifactType.SERIES_MAP in outputs
        assert ArtifactType.STRATEGIC_HANDOFF_NOTE in outputs

    def test_completion_requires_all_three(self) -> None:
        defn = STAGE_DEFINITIONS[WorkflowStage.STRATEGY_POLICY]
        assert len(defn.effective_completion_artifacts) == 3

    def test_next_stage(self) -> None:
        assert STAGE_DEFINITIONS[WorkflowStage.STRATEGY_POLICY].next_stages == [
            WorkflowStage.ARTICLE_SPEC_DEFINITION
        ]

    def test_not_optional(self) -> None:
        assert STAGE_DEFINITIONS[WorkflowStage.STRATEGY_POLICY].optional is False


class TestArticleSpecDefinition:
    def test_owner(self) -> None:
        defn = STAGE_DEFINITIONS[WorkflowStage.ARTICLE_SPEC_DEFINITION]
        assert defn.owner == ModelProvider.CHATGPT

    def test_no_required_inputs(self) -> None:
        assert STAGE_DEFINITIONS[WorkflowStage.ARTICLE_SPEC_DEFINITION].required_inputs == []

    def test_optional_inputs(self) -> None:
        opt = STAGE_DEFINITIONS[WorkflowStage.ARTICLE_SPEC_DEFINITION].optional_inputs
        assert ArtifactType.FREE_PAID_POLICY in opt
        assert ArtifactType.SERIES_MAP in opt

    def test_completion_requires_article_spec(self) -> None:
        defn = STAGE_DEFINITIONS[WorkflowStage.ARTICLE_SPEC_DEFINITION]
        assert defn.effective_completion_artifacts == [ArtifactType.ARTICLE_SPEC]


class TestIssueDiscovery:
    def test_owner(self) -> None:
        assert STAGE_DEFINITIONS[WorkflowStage.ISSUE_DISCOVERY].owner == ModelProvider.CLAUDE

    def test_required_inputs(self) -> None:
        assert STAGE_DEFINITIONS[WorkflowStage.ISSUE_DISCOVERY].required_inputs == [
            ArtifactType.ARTICLE_SPEC
        ]

    def test_outputs(self) -> None:
        outputs = STAGE_DEFINITIONS[WorkflowStage.ISSUE_DISCOVERY].outputs
        assert ArtifactType.ISSUE_MAP in outputs
        assert ArtifactType.OUTLINE_PLAN in outputs
        assert ArtifactType.RESEARCH_GAP_NOTE in outputs

    def test_completion_requires_issue_map_and_outline(self) -> None:
        defn = STAGE_DEFINITIONS[WorkflowStage.ISSUE_DISCOVERY]
        comp = defn.effective_completion_artifacts
        assert ArtifactType.ISSUE_MAP in comp
        assert ArtifactType.OUTLINE_PLAN in comp
        assert ArtifactType.RESEARCH_GAP_NOTE not in comp


class TestClaimAudit:
    def test_required_inputs(self) -> None:
        req = STAGE_DEFINITIONS[WorkflowStage.CLAIM_AUDIT].required_inputs
        assert ArtifactType.ARTICLE_SPEC in req
        assert ArtifactType.ISSUE_MAP in req
        assert ArtifactType.OUTLINE_PLAN in req

    def test_completion_requires_claim_ledger(self) -> None:
        defn = STAGE_DEFINITIONS[WorkflowStage.CLAIM_AUDIT]
        assert defn.effective_completion_artifacts == [ArtifactType.CLAIM_LEDGER]

    def test_next_stages_include_optional_and_drafting(self) -> None:
        ns = STAGE_DEFINITIONS[WorkflowStage.CLAIM_AUDIT].next_stages
        assert WorkflowStage.INSIGHT_ENRICHMENT in ns
        assert WorkflowStage.DRAFTING in ns


class TestInsightEnrichment:
    def test_optional(self) -> None:
        assert STAGE_DEFINITIONS[WorkflowStage.INSIGHT_ENRICHMENT].optional is True

    def test_owner_gemini(self) -> None:
        assert STAGE_DEFINITIONS[WorkflowStage.INSIGHT_ENRICHMENT].owner == ModelProvider.GEMINI

    def test_required_inputs(self) -> None:
        req = STAGE_DEFINITIONS[WorkflowStage.INSIGHT_ENRICHMENT].required_inputs
        assert ArtifactType.ARTICLE_SPEC in req
        assert ArtifactType.CLAIM_LEDGER in req

    def test_next_stage_is_drafting(self) -> None:
        assert STAGE_DEFINITIONS[WorkflowStage.INSIGHT_ENRICHMENT].next_stages == [
            WorkflowStage.DRAFTING
        ]


class TestDrafting:
    def test_owner(self) -> None:
        assert STAGE_DEFINITIONS[WorkflowStage.DRAFTING].owner == ModelProvider.CLAUDE

    def test_required_inputs_count(self) -> None:
        assert len(STAGE_DEFINITIONS[WorkflowStage.DRAFTING].required_inputs) == 5

    def test_completion_requires_draft_article(self) -> None:
        defn = STAGE_DEFINITIONS[WorkflowStage.DRAFTING]
        assert defn.effective_completion_artifacts == [ArtifactType.DRAFT_ARTICLE]


class TestPrePublishReview:
    def test_required_inputs(self) -> None:
        req = STAGE_DEFINITIONS[WorkflowStage.PRE_PUBLISH_REVIEW].required_inputs
        assert ArtifactType.ARTICLE_SPEC in req
        assert ArtifactType.DRAFT_ARTICLE in req
        assert ArtifactType.CLAIM_LEDGER in req

    def test_completion_requires_review_report(self) -> None:
        defn = STAGE_DEFINITIONS[WorkflowStage.PRE_PUBLISH_REVIEW]
        assert defn.effective_completion_artifacts == [ArtifactType.REVIEW_REPORT]

    def test_next_stages_include_routing_targets(self) -> None:
        ns = STAGE_DEFINITIONS[WorkflowStage.PRE_PUBLISH_REVIEW].next_stages
        assert WorkflowStage.DRAFTING in ns
        assert WorkflowStage.CLAIM_AUDIT in ns
        assert WorkflowStage.PUBLISH_READY in ns
        assert WorkflowStage.CONCLUSION_ENHANCEMENT in ns


class TestConclusionEnhancement:
    def test_optional(self) -> None:
        assert STAGE_DEFINITIONS[WorkflowStage.CONCLUSION_ENHANCEMENT].optional is True

    def test_owner_gemini(self) -> None:
        assert STAGE_DEFINITIONS[WorkflowStage.CONCLUSION_ENHANCEMENT].owner == ModelProvider.GEMINI

    def test_next_stages(self) -> None:
        ns = STAGE_DEFINITIONS[WorkflowStage.CONCLUSION_ENHANCEMENT].next_stages
        assert WorkflowStage.PRE_PUBLISH_REVIEW in ns
        assert WorkflowStage.PUBLISH_READY in ns


class TestPublishReady:
    def test_owner_human(self) -> None:
        assert STAGE_DEFINITIONS[WorkflowStage.PUBLISH_READY].owner == ModelProvider.HUMAN

    def test_required_inputs(self) -> None:
        assert STAGE_DEFINITIONS[WorkflowStage.PUBLISH_READY].required_inputs == [
            ArtifactType.PUBLICATION_DECISION
        ]

    def test_no_next_stages(self) -> None:
        assert STAGE_DEFINITIONS[WorkflowStage.PUBLISH_READY].next_stages == []

    def test_no_outputs(self) -> None:
        assert STAGE_DEFINITIONS[WorkflowStage.PUBLISH_READY].outputs == []


# ---------------------------------------------------------------------------
# Query helpers
# ---------------------------------------------------------------------------


class TestOptionalStages:
    def test_insight_enrichment_is_optional(self) -> None:
        optional = get_optional_stages()
        assert WorkflowStage.INSIGHT_ENRICHMENT in optional

    def test_conclusion_enhancement_is_optional(self) -> None:
        optional = get_optional_stages()
        assert WorkflowStage.CONCLUSION_ENHANCEMENT in optional

    def test_only_two_optional_stages(self) -> None:
        assert len(get_optional_stages()) == 2


class TestGetStageForArtifactOutput:
    def test_draft_article_produced_by_drafting(self) -> None:
        assert get_stage_for_artifact_output(ArtifactType.DRAFT_ARTICLE) == WorkflowStage.DRAFTING

    def test_claim_ledger_produced_by_claim_audit(self) -> None:
        assert get_stage_for_artifact_output(ArtifactType.CLAIM_LEDGER) == WorkflowStage.CLAIM_AUDIT

    def test_review_report_produced_by_pre_publish_review(self) -> None:
        assert (
            get_stage_for_artifact_output(ArtifactType.REVIEW_REPORT)
            == WorkflowStage.PRE_PUBLISH_REVIEW
        )


# ---------------------------------------------------------------------------
# Structural invariants
# ---------------------------------------------------------------------------


class TestStructuralInvariants:
    """Cross-cutting checks that should hold for all definitions."""

    def test_next_stages_refer_to_defined_stages(self) -> None:
        for defn in STAGE_DEFINITIONS.values():
            for ns in defn.next_stages:
                assert ns in STAGE_DEFINITIONS, (
                    f"{defn.stage.value} references undefined next_stage {ns.value}"
                )

    def test_completion_artifacts_are_subset_of_outputs(self) -> None:
        for defn in STAGE_DEFINITIONS.values():
            if defn.completion_artifacts:
                for ca in defn.completion_artifacts:
                    assert ca in defn.outputs, (
                        f"{defn.stage.value}: completion artifact {ca.value} "
                        f"not in outputs"
                    )

    def test_no_overlap_required_optional_inputs(self) -> None:
        for defn in STAGE_DEFINITIONS.values():
            overlap = set(defn.required_inputs) & set(defn.optional_inputs)
            assert not overlap, (
                f"{defn.stage.value}: overlap in required/optional: {overlap}"
            )

    def test_every_output_artifact_has_exactly_one_producer(self) -> None:
        """Each artifact type appears in at most one stage's outputs."""
        producers: dict[ArtifactType, list[WorkflowStage]] = {}
        for defn in STAGE_DEFINITIONS.values():
            for at in defn.outputs:
                producers.setdefault(at, []).append(defn.stage)
        for at, stages in producers.items():
            assert len(stages) == 1, (
                f"{at.value} produced by multiple stages: "
                f"{[s.value for s in stages]}"
            )

    def test_description_is_set_for_all_stages(self) -> None:
        for defn in STAGE_DEFINITIONS.values():
            assert defn.description, f"{defn.stage.value} has no description"
