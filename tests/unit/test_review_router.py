from app.domain.enums import Severity, WorkflowStage
from app.routing.review_router import suggest_return_stage

def test_severity_c_routes_to_claim_audit() -> None:
    assert suggest_return_stage(Severity.C) == WorkflowStage.CLAIM_AUDIT

def test_severity_d_routes_to_issue_discovery() -> None:
    assert suggest_return_stage(Severity.D) == WorkflowStage.ISSUE_DISCOVERY
