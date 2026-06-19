from datetime import date
from enum import Enum as PyEnum

from sqlalchemy import (
    Integer,
    Float,
    Date,
    Enum,
    ForeignKey
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship
)

from app.models.base import Base


class EMIStatus(str, PyEnum):
    PENDING = "PENDING"
    PAID = "PAID"
    OVERDUE = "OVERDUE"
    PARTIAL = "PARTIAL"


class EMISchedule(Base):
    __tablename__ = "emi_schedules"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    loan_id: Mapped[int] = mapped_column(
        ForeignKey("loans.id")
    )

    emi_number: Mapped[int] = mapped_column(
        Integer
    )

    due_date: Mapped[date] = mapped_column(
        Date
    )

    principal_amount: Mapped[float] = mapped_column(
        Float
    )

    interest_amount: Mapped[float] = mapped_column(
        Float
    )

    emi_amount: Mapped[float] = mapped_column(
        Float
    )

    outstanding_balance: Mapped[float] = mapped_column(
        Float
    )

    status: Mapped[EMIStatus] = mapped_column(
        Enum(EMIStatus),
        default=EMIStatus.PENDING
    )

    loan = relationship(
        "Loan",
        back_populates="emis"
    )

    payments = relationship(
        "Payment",
        back_populates="emi"
    )