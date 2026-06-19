from datetime import datetime

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.loan import (
    Loan,
    LoanStatus
)

from app.models.user import User

from app.schemas.loan import LoanCreate

from app.services.emi_service import (
    generate_emi_schedule
)
def create_loan(
    db: Session,
    customer_id: int,
    payload: LoanCreate
):

    if payload.loan_amount < 10000:
        raise HTTPException(
            status_code=400,
            detail="Minimum loan amount is 10000"
        )

    if payload.loan_amount > 5000000:
        raise HTTPException(
            status_code=400,
            detail="Maximum loan amount is 5000000"
        )

    loan = Loan(
        customer_id=customer_id,
        loan_amount=payload.loan_amount,
        loan_type=payload.loan_type,
        interest_rate=payload.interest_rate,
        tenure_months=payload.tenure_months,
        purpose=payload.purpose,
        status=LoanStatus.SUBMITTED,
        outstanding_balance=payload.loan_amount
    )

    db.add(loan)

    db.commit()

    db.refresh(loan)

    return loan
def get_my_loans(
    db: Session,
    customer_id: int
):

    loans = (
        db.query(Loan)
        .filter(
            Loan.customer_id == customer_id
        )
        .all()
    )

    return loans
def get_loan_by_id(
    db: Session,
    loan_id: int
):

    loan = (
        db.query(Loan)
        .filter(
            Loan.id == loan_id
        )
        .first()
    )

    if not loan:
        raise HTTPException(
            status_code=404,
            detail="Loan not found"
        )

    return loan
def approve_loan(
    db: Session,
    loan_id: int,
    officer_id: int,
    remarks: str
):

    loan = (
        db.query(Loan)
        .filter(
            Loan.id == loan_id
        )
        .first()
    )

    if not loan:
        raise HTTPException(
            status_code=404,
            detail="Loan not found"
        )

    loan.status = LoanStatus.APPROVED

    loan.approved_date = datetime.utcnow()

    loan.remarks = remarks

    db.commit()

    generate_emi_schedule(
        db,
        loan
    )

    return {
        "message": "Loan Approved"
    }
def reject_loan(
    db: Session,
    loan_id: int,
    officer_id: int,
    remarks: str
):

    loan = (
        db.query(Loan)
        .filter(
            Loan.id == loan_id
        )
        .first()
    )

    if not loan:
        raise HTTPException(
            status_code=404,
            detail="Loan not found"
        )

    loan.status = LoanStatus.REJECTED

    loan.remarks = remarks

    db.commit()

    return {
        "message": "Loan Rejected"
    }
def disburse_loan(
    db: Session,
    loan_id: int
):

    loan = (
        db.query(Loan)
        .filter(
            Loan.id == loan_id
        )
        .first()
    )

    if not loan:
        raise HTTPException(
            status_code=404,
            detail="Loan not found"
        )

    loan.status = LoanStatus.DISBURSED

    loan.disbursed_date = datetime.utcnow()

    db.commit()

    return {
        "message": "Loan Disbursed"
    }
from datetime import date


def get_overdue_details(
    db: Session,
    loan_id: int
):
    from app.models.emi import (
        EMISchedule,
        EMIStatus
    )

    emi = (
        db.query(EMISchedule)
        .filter(
            EMISchedule.loan_id == loan_id,
            EMISchedule.status == EMIStatus.OVERDUE
        )
        .first()
    )

    if not emi:
        return {
            "overdue_days": 0,
            "penalty_amount": 0,
            "total_due": 0
        }

    overdue_days = (
        date.today()
        - emi.due_date
    ).days

    penalty = emi.emi_amount * 0.02

    return {
        "overdue_days": overdue_days,
        "penalty_amount": round(
            penalty,
            2
        ),
        "total_due": round(
            emi.emi_amount + penalty,
            2
        )
    }