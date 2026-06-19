from pydantic import BaseModel
from datetime import date


class EMIResponse(BaseModel):
    id: int
    emi_number: int
    due_date: date

    principal_amount: float
    interest_amount: float
    emi_amount: float

    outstanding_balance: float

    status: str

    class Config:
        from_attributes = True


class PayEMIRequest(BaseModel):
    amount: float


class OverdueResponse(BaseModel):
    overdue_days: int
    penalty_amount: float
    total_due: float