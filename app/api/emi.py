from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user

from app.schemas.emi import PayEMIRequest

from app.services.emi_service import (
    get_emi_schedule,
    get_pending_emis,
    pay_emi
)

router = APIRouter(
    prefix="/emi",
    tags=["EMI"]
)


@router.get("/loan/{loan_id}")
def emi_schedule(
    loan_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_emi_schedule(
        db,
        loan_id
    )


@router.get("/pending")
def pending_emis(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_pending_emis(
        db,
        current_user.id
    )


@router.post("/{emi_id}/pay")
def pay(
    emi_id: int,
    payload: PayEMIRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return pay_emi(
        db,
        emi_id,
        payload.amount,
        current_user.id
    )