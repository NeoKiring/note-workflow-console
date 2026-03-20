from enum import StrEnum

class ModelProvider(StrEnum):
    CHATGPT = "chatgpt"
    CLAUDE = "claude"
    GEMINI = "gemini"
    HUMAN = "human"

class WorkflowStage(StrEnum):
    STRATEGY_POLICY = "strategy_policy"
    ARTICLE_SPEC_DEFINITION = "article_spec_definition"
    ISSUE_DISCOVERY = "issue_discovery"
    CLAIM_AUDIT = "claim_audit"
    INSIGHT_ENRICHMENT = "insight_enrichment"
    DRAFTING = "drafting"
    PRE_PUBLISH_REVIEW = "pre_publish_review"
    CONCLUSION_ENHANCEMENT = "conclusion_enhancement"
    PUBLISH_READY = "publish_ready"

class ArtifactStatus(StrEnum):
    DRAFT = "draft"
    REVIEWED = "reviewed"
    APPROVED = "approved"
    ARCHIVED = "archived"

class Severity(StrEnum):
    A = "A"
    B = "B"
    C = "C"
    D = "D"

class ArtifactType(StrEnum):
    FREE_PAID_POLICY = "FREE_PAID_POLICY"
    SERIES_MAP = "SERIES_MAP"
    STRATEGIC_HANDOFF_NOTE = "STRATEGIC_HANDOFF_NOTE"
    ARTICLE_SPEC = "ARTICLE_SPEC"
    PROJECT_CONTROL_NOTE = "PROJECT_CONTROL_NOTE"
    ISSUE_MAP = "ISSUE_MAP"
    OUTLINE_PLAN = "OUTLINE_PLAN"
    RESEARCH_GAP_NOTE = "RESEARCH_GAP_NOTE"
    CLAIM_LEDGER = "CLAIM_LEDGER"
    RISK_REGISTER = "RISK_REGISTER"
    HANDOFF_NOTE = "HANDOFF_NOTE"
    INSIGHT_MEMO = "INSIGHT_MEMO"
    DIFFERENTIATION_NOTE = "DIFFERENTIATION_NOTE"
    EYECATCH_BRIEF = "EYECATCH_BRIEF"
    DRAFT_ARTICLE = "DRAFT_ARTICLE"
    REVISION_LOG = "REVISION_LOG"
    REVIEW_REPORT = "REVIEW_REPORT"
    PUBLICATION_DECISION = "PUBLICATION_DECISION"
    CONCLUSION_ENHANCEMENT_NOTE = "CONCLUSION_ENHANCEMENT_NOTE"
