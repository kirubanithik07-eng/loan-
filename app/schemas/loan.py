from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class LoanCreate(BaseModel):
    loan_amount: float = Field(gt=10000)
    loan_type: str
    interest_rate: float
    tenure_months: int
    purpose: str


class ApprovalRequest(BaseModel):
    remarks: str


class LoanResponse(BaseModel):
    id: int
    loan_amount: float
    loan_type: str
    interest_rate: float
    tenure_months: int
    purpose: str
    status: str
    application_date: datetime

    class Config:
        from_attributes = True


class LoanStatusResponse(BaseModel):
    id: int
    status: str
    remarks: Optional[str]

    class Config:
        from_attributes = True