from pydantic import BaseModel
from datetime import datetime


class PaymentResponse(BaseModel):
    id: int

    amount_paid: float

    penalty_amount: float

    payment_mode: str

    transaction_reference: str

    payment_date: datetime

    class Config:
        from_attributes = True