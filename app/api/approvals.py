from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import (
    get_current_user,
    require_loan_officer
)

from app.schemas.loan import ApprovalRequest

from app.services.loan_service import (
    approve_loan,
    reject_loan,
    disburse_loan
)

router = APIRouter(
    prefix="/loans",
    tags=["Loan Approval"]
)


@router.patch("/{loan_id}/approve")
def approve(
    loan_id: int,
    payload: ApprovalRequest,
    db: Session = Depends(get_db),
    current_user=Depends(require_loan_officer)
):
    return approve_loan(
        db,
        loan_id,
        current_user.id,
        payload.remarks
    )


@router.patch("/{loan_id}/reject")
def reject(
    loan_id: int,
    payload: ApprovalRequest,
    db: Session = Depends(get_db),
    current_user=Depends(require_loan_officer)
):
    return reject_loan(
        db,
        loan_id,
        current_user.id,
        payload.remarks
    )


@router.patch("/{loan_id}/disburse")
def disburse(
    loan_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_loan_officer)
):
    return disburse_loan(
        db,
        loan_id
    )