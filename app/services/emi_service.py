from datetime import date, timedelta
import uuid

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.emi import EMISchedule, EMIStatus
from app.models.loan import Loan, LoanStatus
from app.models.payment import Payment


def calculate_emi(
    principal: float,
    annual_rate: float,
    tenure: int
):
    monthly_rate = annual_rate / (12 * 100)

    emi = (
        principal
        * monthly_rate
        * ((1 + monthly_rate) ** tenure)
    ) / (
        ((1 + monthly_rate) ** tenure) - 1
    )

    return round(emi, 2)


def generate_emi_schedule(
    db: Session,
    loan: Loan
):
    emi_amount = calculate_emi(
        loan.loan_amount,
        loan.interest_rate,
        loan.tenure_months
    )

    balance = loan.loan_amount

    monthly_rate = (
        loan.interest_rate / 12 / 100
    )

    for month in range(
        1,
        loan.tenure_months + 1
    ):
        interest = balance * monthly_rate

        principal = emi_amount - interest

        balance -= principal

        emi = EMISchedule(
            loan_id=loan.id,
            emi_number=month,
            due_date=date.today()
            + timedelta(days=30 * month),

            principal_amount=round(
                principal,
                2
            ),

            interest_amount=round(
                interest,
                2
            ),

            emi_amount=round(
                emi_amount,
                2
            ),

            outstanding_balance=max(
                round(balance, 2),
                0
            ),

            status=EMIStatus.PENDING
        )

        db.add(emi)

    db.commit()


def get_emi_schedule(
    db: Session,
    loan_id: int
):
    emis = (
        db.query(EMISchedule)
        .filter(
            EMISchedule.loan_id == loan_id
        )
        .all()
    )

    return emis


def get_pending_emis(
    db: Session,
    customer_id: int
):
    emis = (
        db.query(EMISchedule)
        .join(Loan)
        .filter(
            Loan.customer_id == customer_id,
            EMISchedule.status.in_(
                [
                    EMIStatus.PENDING,
                    EMIStatus.OVERDUE
                ]
            )
        )
        .all()
    )

    return emis


def pay_emi(
    db: Session,
    emi_id: int,
    amount: float,
    customer_id: int
):
    emi = (
        db.query(EMISchedule)
        .filter(
            EMISchedule.id == emi_id
        )
        .first()
    )

    if not emi:
        raise HTTPException(
            status_code=404,
            detail="EMI not found"
        )

    if emi.status == EMIStatus.PAID:
        raise HTTPException(
            status_code=400,
            detail="EMI already paid"
        )

    penalty = 0

    if date.today() > emi.due_date:
        penalty = emi.emi_amount * 0.02

    payment = Payment(
        loan_id=emi.loan_id,
        emi_id=emi.id,
        amount_paid=amount,
        penalty_amount=penalty,
        payment_mode="ONLINE",
        transaction_reference=str(
            uuid.uuid4()
        )
    )

    db.add(payment)

    emi.status = EMIStatus.PAID

    loan = (
        db.query(Loan)
        .filter(
            Loan.id == emi.loan_id
        )
        .first()
    )

    if loan:
        loan.outstanding_balance -= (
            emi.principal_amount
        )

        if (
            loan.outstanding_balance <= 0
        ):
            loan.status = (
                LoanStatus.CLOSED
            )

    db.commit()

    return {
        "message": "EMI paid successfully"
    }