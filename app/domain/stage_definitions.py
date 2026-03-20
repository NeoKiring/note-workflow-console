from pydantic import BaseModel, Field

from app.domain.enums import ArtifactType, ModelProvider, WorkflowStage

class StageDefinition(BaseModel):
    stage: WorkflowStage
    owner: ModelProvider
    required_inputs: list[ArtifactType] = Field(default_factory=list)
    optional_inputs: list[ArtifactType] = Field(default_factory=list)
    outputs: list[ArtifactType] = Field(default_factory=list)
    next_stages: list[WorkflowStage] = Field(default_factory=list)
    optional: bool = False

STAGE_DEFINITIONS: dict[WorkflowStage, StageDefinition] = {
    WorkflowStage.STRATEGY_POLICY: StageDefinition(
        stage=WorkflowStage.STRATEGY_POLICY,
        owner=ModelProvider.CHATGPT,
        outputs=[
            ArtifactType.FREE_PAID_POLICY,
            ArtifactType.SERIES_MAP,
            ArtifactType.STRATEGIC_HANDOFF_NOTE,
        ],
        next_stages=[WorkflowStage.ARTICLE_SPEC_DEFINITION],
    ),
    WorkflowStage.ARTICLE_SPEC_DEFINITION: StageDefinition(
        stage=WorkflowStage.ARTICLE_SPEC_DEFINITION,
        owner=ModelProvider.CHATGPT,
        optional_inputs=[
            ArtifactType.FREE_PAID_POLICY,
            ArtifactType.SERIES_MAP,
            ArtifactType.EYECATCH_BRIEF,
        ],
        outputs=[ArtifactType.ARTICLE_SPEC, ArtifactType.PROJECT_CONTROL_NOTE],
        next_stages=[WorkflowStage.ISSUE_DISCOVERY],
    ),
    WorkflowStage.ISSUE_DISCOVERY: StageDefinition(
        stage=WorkflowStage.ISSUE_DISCOVERY,
        owner=ModelProvider.CLAUDE,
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
        next_stages=[WorkflowStage.CLAIM_AUDIT],
    ),
    WorkflowStage.CLAIM_AUDIT: StageDefinition(
        stage=WorkflowStage.CLAIM_AUDIT,
        owner=ModelProvider.CHATGPT,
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
        next_stages=[WorkflowStage.INSIGHT_ENRICHMENT, WorkflowStage.DRAFTING],
    ),
    WorkflowStage.INSIGHT_ENRICHMENT: StageDefinition(
        stage=WorkflowStage.INSIGHT_ENRICHMENT,
        owner=ModelProvider.GEMINI,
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
    WorkflowStage.DRAFTING: StageDefinition(
        stage=WorkflowStage.DRAFTING,
        owner=ModelProvider.CLAUDE,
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
        next_stages=[WorkflowStage.PRE_PUBLISH_REVIEW],
    ),
    WorkflowStage.PRE_PUBLISH_REVIEW: StageDefinition(
        stage=WorkflowStage.PRE_PUBLISH_REVIEW,
        owner=ModelProvider.CHATGPT,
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
        next_stages=[
            WorkflowStage.DRAFTING,
            WorkflowStage.ISSUE_DISCOVERY,
            WorkflowStage.CLAIM_AUDIT,
            WorkflowStage.CONCLUSION_ENHANCEMENT,
            WorkflowStage.PUBLISH_READY,
        ],
    ),
    WorkflowStage.CONCLUSION_ENHANCEMENT: StageDefinition(
        stage=WorkflowStage.CONCLUSION_ENHANCEMENT,
        owner=ModelProvider.GEMINI,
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
    WorkflowStage.PUBLISH_READY: StageDefinition(
        stage=WorkflowStage.PUBLISH_READY,
        owner=ModelProvider.HUMAN,
        required_inputs=[ArtifactType.PUBLICATION_DECISION],
        outputs=[],
        next_stages=[],
    ),
}
