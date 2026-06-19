from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user

from app.services.payment_service import (
    payment_history,
    payment_history_by_loan
)

router = APIRouter(
    prefix="/payments",
    tags=["Payments"]
)


@router.get("/history")
def history(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return payment_history(
        db,
        current_user.id
    )


@router.get("/loan/{loan_id}")
def loan_history(
    loan_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return payment_history_by_loan(
        db,
        loan_id
    )