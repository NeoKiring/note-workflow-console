from app.domain.enums import Severity, WorkflowStage

DEFAULT_REVIEW_ROUTING: dict[Severity, WorkflowStage] = {
    Severity.A: WorkflowStage.DRAFTING,
    Severity.B: WorkflowStage.DRAFTING,
    Severity.C: WorkflowStage.CLAIM_AUDIT,
    Severity.D: WorkflowStage.ISSUE_DISCOVERY,
}

def suggest_return_stage(severity: Severity) -> WorkflowStage:
    return DEFAULT_REVIEW_ROUTING[severity]
