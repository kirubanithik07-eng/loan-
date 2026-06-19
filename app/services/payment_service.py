from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.payment import Payment
from app.models.loan import Loan


def payment_history(
    db: Session,
    customer_id: int
):
    """
    Logged-in customer payment history
    """

    payments = (
        db.query(Payment)
        .join(Loan)
        .filter(
            Loan.customer_id == customer_id
        )
        .order_by(
            Payment.payment_date.desc()
        )
        .all()
    )

    return payments


def payment_history_by_loan(
    db: Session,
    loan_id: int
):
    """
    Payment history for specific loan
    """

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

    payments = (
        db.query(Payment)
        .filter(
            Payment.loan_id == loan_id
        )
        .order_by(
            Payment.payment_date.desc()
        )
        .all()
    )

    return payments


def get_payment_by_id(
    db: Session,
    payment_id: int
):
    payment = (
        db.query(Payment)
        .filter(
            Payment.id == payment_id
        )
        .first()
    )

    if not payment:
        raise HTTPException(
            status_code=404,
            detail="Payment not found"
        )

    return payment


def total_collection_amount(
    db: Session
):
    payments = (
        db.query(Payment)
        .all()
    )

    total = sum(
        payment.amount_paid +
        payment.penalty_amount
        for payment in payments
    )

    return round(total, 2)