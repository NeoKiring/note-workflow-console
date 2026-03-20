"""Tests for app.validators.stage_validator.

Validates input-sufficiency detection, stage completion checks,
transition guards, and next-stage suggestions.
"""

from app.domain.enums import ArtifactStatus, ArtifactType, ModelProvider, WorkflowStage
from app.domain.models import ArticleCase, ArtifactRecord
from app.validators.stage_validator import (
    can_transition_to,
    check_stage_completion,
    check_stage_readiness,
    missing_inputs_for_stage,
    suggest_next_stages,
)

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _make_case(
    stage: WorkflowStage,
    artifact_types: list[ArtifactType] | None = None,
) -> ArticleCase:
    """Create a minimal ArticleCase with the given stage and artifacts."""
    artifacts = []
    for at in artifact_types or []:
        artifacts.append(
            ArtifactRecord(
                artifact_id=f"{at.value}-v1",
                artifact_type=at,
                stage=stage,
                owner=ModelProvider.HUMAN,
                status=ArtifactStatus.DRAFT,
                payload={},
            )
        )
    return ArticleCase(
        project_id="p1",
        case_id="c1",
        title="test",
        theme="test",
        current_stage=stage,
        artifacts=artifacts,
    )


# ---------------------------------------------------------------------------
# missing_inputs_for_stage
# ---------------------------------------------------------------------------


class TestMissingInputsForStage:
    def test_strategy_policy_has_no_required_inputs(self) -> None:
        case = _make_case(WorkflowStage.STRATEGY_POLICY)
        assert missing_inputs_for_stage(case) == []

    def test_issue_discovery_missing_article_spec(self) -> None:
        case = _make_case(WorkflowStage.ISSUE_DISCOVERY)
        missing = missing_inputs_for_stage(case)
        assert ArtifactType.ARTICLE_SPEC in missing

    def test_issue_discovery_satisfied(self) -> None:
        case = _make_case(
            WorkflowStage.ISSUE_DISCOVERY,
            [ArtifactType.ARTICLE_SPEC],
        )
        assert missing_inputs_for_stage(case) == []

    def test_drafting_missing_multiple(self) -> None:
        case = _make_case(
            WorkflowStage.DRAFTING,
            [ArtifactType.ARTICLE_SPEC],
        )
        missing = missing_inputs_for_stage(case)
        assert ArtifactType.ISSUE_MAP in missing
        assert ArtifactType.OUTLINE_PLAN in missing
        assert ArtifactType.CLAIM_LEDGER in missing
        assert ArtifactType.HANDOFF_NOTE in missing

    def test_drafting_all_required_present(self) -> None:
        case = _make_case(
            WorkflowStage.DRAFTING,
            [
                ArtifactType.ARTICLE_SPEC,
                ArtifactType.ISSUE_MAP,
                ArtifactType.OUTLINE_PLAN,
                ArtifactType.CLAIM_LEDGER,
                ArtifactType.HANDOFF_NOTE,
            ],
        )
        assert missing_inputs_for_stage(case) == []

    def test_publish_ready_missing_publication_decision(self) -> None:
        case = _make_case(WorkflowStage.PUBLISH_READY)
        missing = missing_inputs_for_stage(case)
        assert ArtifactType.PUBLICATION_DECISION in missing


# ---------------------------------------------------------------------------
# check_stage_readiness
# ---------------------------------------------------------------------------


class TestCheckStageReadiness:
    def test_ready_when_all_required_present(self) -> None:
        case = _make_case(
            WorkflowStage.ISSUE_DISCOVERY,
            [ArtifactType.ARTICLE_SPEC],
        )
        result = check_stage_readiness(case)
        assert result.ready is True
        assert result.missing_required == []

    def test_not_ready_when_required_missing(self) -> None:
        case = _make_case(WorkflowStage.ISSUE_DISCOVERY)
        result = check_stage_readiness(case)
        assert result.ready is False
        assert ArtifactType.ARTICLE_SPEC in result.missing_required

    def test_optional_inputs_tracked(self) -> None:
        case = _make_case(
            WorkflowStage.ISSUE_DISCOVERY,
            [ArtifactType.ARTICLE_SPEC, ArtifactType.PROJECT_CONTROL_NOTE],
        )
        result = check_stage_readiness(case)
        assert ArtifactType.PROJECT_CONTROL_NOTE in result.available_optional
        assert ArtifactType.FREE_PAID_POLICY in result.missing_optional

    def test_check_readiness_for_different_stage(self) -> None:
        """Can check readiness for a stage other than current_stage."""
        case = _make_case(
            WorkflowStage.STRATEGY_POLICY,
            [ArtifactType.ARTICLE_SPEC],
        )
        result = check_stage_readiness(case, stage=WorkflowStage.ISSUE_DISCOVERY)
        assert result.ready is True
        assert result.stage == WorkflowStage.ISSUE_DISCOVERY


# ---------------------------------------------------------------------------
# check_stage_completion
# ---------------------------------------------------------------------------


class TestCheckStageCompletion:
    def test_issue_discovery_complete_with_map_and_outline(self) -> None:
        """RESEARCH_GAP_NOTE is not required for completion."""
        case = _make_case(
            WorkflowStage.ISSUE_DISCOVERY,
            [ArtifactType.ISSUE_MAP, ArtifactType.OUTLINE_PLAN],
        )
        result = check_stage_completion(case)
        assert result.complete is True

    def test_issue_discovery_incomplete_without_outline(self) -> None:
        case = _make_case(
            WorkflowStage.ISSUE_DISCOVERY,
            [ArtifactType.ISSUE_MAP],
        )
        result = check_stage_completion(case)
        assert result.complete is False
        assert ArtifactType.OUTLINE_PLAN in result.missing_outputs

    def test_drafting_complete_with_draft_article(self) -> None:
        """REVISION_LOG is not required for completion."""
        case = _make_case(
            WorkflowStage.DRAFTING,
            [ArtifactType.DRAFT_ARTICLE],
        )
        result = check_stage_completion(case)
        assert result.complete is True

    def test_claim_audit_complete_with_claim_ledger(self) -> None:
        case = _make_case(
            WorkflowStage.CLAIM_AUDIT,
            [ArtifactType.CLAIM_LEDGER],
        )
        result = check_stage_completion(case)
        assert result.complete is True

    def test_strategy_policy_requires_all_three_outputs(self) -> None:
        case = _make_case(
            WorkflowStage.STRATEGY_POLICY,
            [ArtifactType.FREE_PAID_POLICY, ArtifactType.SERIES_MAP],
        )
        result = check_stage_completion(case)
        assert result.complete is False
        assert ArtifactType.STRATEGIC_HANDOFF_NOTE in result.missing_outputs

    def test_publish_ready_has_no_outputs(self) -> None:
        """publish_ready has no outputs, so it's trivially complete."""
        case = _make_case(WorkflowStage.PUBLISH_READY)
        result = check_stage_completion(case)
        assert result.complete is True


# ---------------------------------------------------------------------------
# can_transition_to
# ---------------------------------------------------------------------------


class TestCanTransitionTo:
    def test_valid_transition_issue_to_claim(self) -> None:
        case = _make_case(
            WorkflowStage.ISSUE_DISCOVERY,
            [
                ArtifactType.ARTICLE_SPEC,
                ArtifactType.ISSUE_MAP,
                ArtifactType.OUTLINE_PLAN,
            ],
        )
        result = can_transition_to(case, WorkflowStage.CLAIM_AUDIT)
        assert result.allowed is True

    def test_invalid_transition_not_in_next_stages(self) -> None:
        case = _make_case(WorkflowStage.STRATEGY_POLICY)
        result = can_transition_to(case, WorkflowStage.DRAFTING)
        assert result.allowed is False
        assert "not a valid successor" in result.reason

    def test_invalid_transition_missing_inputs(self) -> None:
        """Transition to claim_audit without required artifacts."""
        case = _make_case(WorkflowStage.ISSUE_DISCOVERY)
        result = can_transition_to(case, WorkflowStage.CLAIM_AUDIT)
        assert result.allowed is False
        assert "Missing required inputs" in result.reason

    def test_claim_audit_can_skip_to_drafting(self) -> None:
        """claim_audit -> drafting (skipping insight_enrichment)."""
        case = _make_case(
            WorkflowStage.CLAIM_AUDIT,
            [
                ArtifactType.ARTICLE_SPEC,
                ArtifactType.ISSUE_MAP,
                ArtifactType.OUTLINE_PLAN,
                ArtifactType.CLAIM_LEDGER,
                ArtifactType.HANDOFF_NOTE,
            ],
        )
        result = can_transition_to(case, WorkflowStage.DRAFTING)
        assert result.allowed is True

    def test_pre_publish_review_to_publish_ready(self) -> None:
        case = _make_case(
            WorkflowStage.PRE_PUBLISH_REVIEW,
            [ArtifactType.PUBLICATION_DECISION],
        )
        result = can_transition_to(case, WorkflowStage.PUBLISH_READY)
        assert result.allowed is True


# ---------------------------------------------------------------------------
# suggest_next_stages
# ---------------------------------------------------------------------------


class TestSuggestNextStages:
    def test_strategy_policy_suggests_article_spec(self) -> None:
        case = _make_case(WorkflowStage.STRATEGY_POLICY)
        suggestions = suggest_next_stages(case)
        assert suggestions == [WorkflowStage.ARTICLE_SPEC_DEFINITION]

    def test_claim_audit_suggests_drafting_when_insight_inputs_missing(self) -> None:
        """When insight_enrichment required inputs are not met, suggest only drafting."""
        case = _make_case(
            WorkflowStage.CLAIM_AUDIT,
            [
                ArtifactType.ARTICLE_SPEC,
                ArtifactType.ISSUE_MAP,
                ArtifactType.OUTLINE_PLAN,
                ArtifactType.CLAIM_LEDGER,
                ArtifactType.HANDOFF_NOTE,
            ],
        )
        suggestions = suggest_next_stages(case)
        # insight_enrichment is optional AND its required inputs are met
        assert WorkflowStage.INSIGHT_ENRICHMENT in suggestions
        assert WorkflowStage.DRAFTING in suggestions

    def test_claim_audit_without_handoff_skips_insight(self) -> None:
        """insight_enrichment requires HANDOFF_NOTE; without it, it's excluded."""
        case = _make_case(
            WorkflowStage.CLAIM_AUDIT,
            [
                ArtifactType.ARTICLE_SPEC,
                ArtifactType.ISSUE_MAP,
                ArtifactType.OUTLINE_PLAN,
                ArtifactType.CLAIM_LEDGER,
            ],
        )
        suggestions = suggest_next_stages(case)
        # insight_enrichment excluded (missing HANDOFF_NOTE, optional so silently skipped)
        assert WorkflowStage.INSIGHT_ENRICHMENT not in suggestions
        # drafting also excluded (missing HANDOFF_NOTE, NOT optional)
        assert WorkflowStage.DRAFTING not in suggestions

    def test_pre_publish_review_suggests_multiple(self) -> None:
        case = _make_case(
            WorkflowStage.PRE_PUBLISH_REVIEW,
            [
                ArtifactType.ARTICLE_SPEC,
                ArtifactType.DRAFT_ARTICLE,
                ArtifactType.CLAIM_LEDGER,
                ArtifactType.ISSUE_MAP,
                ArtifactType.OUTLINE_PLAN,
                ArtifactType.HANDOFF_NOTE,
                ArtifactType.PUBLICATION_DECISION,
            ],
        )
        suggestions = suggest_next_stages(case)
        assert WorkflowStage.DRAFTING in suggestions
        assert WorkflowStage.PUBLISH_READY in suggestions

    def test_publish_ready_has_no_suggestions(self) -> None:
        case = _make_case(WorkflowStage.PUBLISH_READY)
        assert suggest_next_stages(case) == []


# ---------------------------------------------------------------------------
# Optional stage handling
# ---------------------------------------------------------------------------


class TestOptionalStageHandling:
    def test_insight_enrichment_skippable(self) -> None:
        """Can go from claim_audit directly to drafting, bypassing insight_enrichment."""
        case = _make_case(
            WorkflowStage.CLAIM_AUDIT,
            [
                ArtifactType.ARTICLE_SPEC,
                ArtifactType.ISSUE_MAP,
                ArtifactType.OUTLINE_PLAN,
                ArtifactType.CLAIM_LEDGER,
                ArtifactType.HANDOFF_NOTE,
            ],
        )
        result = can_transition_to(case, WorkflowStage.DRAFTING)
        assert result.allowed is True

    def test_conclusion_enhancement_skippable(self) -> None:
        """Can go from pre_publish_review directly to publish_ready."""
        case = _make_case(
            WorkflowStage.PRE_PUBLISH_REVIEW,
            [ArtifactType.PUBLICATION_DECISION],
        )
        result = can_transition_to(case, WorkflowStage.PUBLISH_READY)
        assert result.allowed is True
