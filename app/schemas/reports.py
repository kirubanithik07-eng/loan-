from pydantic import BaseModel


class LoanSummaryReport(BaseModel):
    total_approved_loans: int
    total_disbursed_amount: float
    pending_approvals: int


class CollectionReport(BaseModel):
    total_collected: float
    monthly_collection: float


class OverdueReport(BaseModel):
    overdue_loans: int
    total_penalty: float