class WorkflowError(Exception):
    """workflow 関連の基底例外。"""

class ValidationError(WorkflowError):
    """artifact / stage validation エラー。"""
