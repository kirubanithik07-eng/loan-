from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.loan import Loan, LoanStatus
from app.models.payment import Payment
from app.models.emi import (
    EMISchedule,
    EMIStatus
)


def loan_summary(db: Session):
    """
    Loan Summary Report
    """

    total_approved_loans = (
        db.query(Loan)
        .filter(
            Loan.status == LoanStatus.APPROVED
        )
        .count()
    )

    total_disbursed_amount = (
        db.query(
            func.coalesce(
                func.sum(
                    Loan.loan_amount
                ),
                0
            )
        )
        .filter(
            Loan.status == LoanStatus.DISBURSED
        )
        .scalar()
    )

    pending_approvals = (
        db.query(Loan)
        .filter(
            Loan.status == LoanStatus.UNDER_REVIEW
        )
        .count()
    )

    return {
        "total_approved_loans":
            total_approved_loans,

        "total_disbursed_amount":
            float(total_disbursed_amount),

        "pending_approvals":
            pending_approvals
    }


def collection_report(db: Session):
    """
    Collection Report
    """

    total_collected = (
        db.query(
            func.coalesce(
                func.sum(
                    Payment.amount_paid
                ),
                0
            )
        )
        .scalar()
    )

    total_penalty = (
        db.query(
            func.coalesce(
                func.sum(
                    Payment.penalty_amount
                ),
                0
            )
        )
        .scalar()
    )

    return {
        "total_collected":
            float(total_collected),

        "total_penalty":
            float(total_penalty),

        "grand_total":
            float(
                total_collected +
                total_penalty
            )
    }


def overdue_report(db: Session):
    """
    Overdue Loans Report
    """

    overdue_loans = (
        db.query(EMISchedule)
        .filter(
            EMISchedule.status
            == EMIStatus.OVERDUE
        )
        .count()
    )

    total_overdue_amount = (
        db.query(
            func.coalesce(
                func.sum(
                    EMISchedule.emi_amount
                ),
                0
            )
        )
        .filter(
            EMISchedule.status
            == EMIStatus.OVERDUE
        )
        .scalar()
    )

    return {
        "overdue_loans":
            overdue_loans,

        "total_overdue_amount":
            float(
                total_overdue_amount
            )
    }