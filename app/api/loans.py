from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.schemas.loan import LoanCreate
from app.services.loan_service import (
    create_loan,
    get_my_loans,
    get_loan_by_id
)

router = APIRouter(
    prefix="/loans",
    tags=["Loans"]
)


@router.post("/apply")
def apply_loan(
    payload: LoanCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return create_loan(
        db,
        current_user.id,
        payload
    )


@router.get("/my-applications")
def my_loans(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_my_loans(
        db,
        current_user.id
    )


@router.get("/{loan_id}")
def get_loan(
    loan_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_loan_by_id(
        db,
        loan_id
    )