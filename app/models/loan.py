from datetime import datetime
from enum import Enum as PyEnum

from sqlalchemy import (
    Integer,
    Float,
    String,
    DateTime,
    Enum,
    ForeignKey
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship
)

from app.models.base import Base


class LoanStatus(str, PyEnum):
    DRAFT = "DRAFT"
    SUBMITTED = "SUBMITTED"
    UNDER_REVIEW = "UNDER_REVIEW"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    DISBURSED = "DISBURSED"
    CLOSED = "CLOSED"


class Loan(Base):
    __tablename__ = "loans"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    customer_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    loan_amount: Mapped[float] = mapped_column(
        Float
    )

    loan_type: Mapped[str] = mapped_column(
        String(50)
    )

    interest_rate: Mapped[float] = mapped_column(
        Float
    )

    tenure_months: Mapped[int] = mapped_column(
        Integer
    )

    purpose: Mapped[str] = mapped_column(
        String(255)
    )

    status: Mapped[LoanStatus] = mapped_column(
        Enum(LoanStatus),
        default=LoanStatus.DRAFT
    )

    application_date: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )

    approved_date: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=True
    )

    disbursed_date: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=True
    )

    remarks: Mapped[str] = mapped_column(
        String(500),
        nullable=True
    )

    outstanding_balance: Mapped[float] = mapped_column(
        Float,
        default=0
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )

    customer = relationship(
        "User",
        back_populates="loans"
    )

    emis = relationship(
        "EMISchedule",
        back_populates="loan",
        cascade="all, delete"
    )

    payments = relationship(
        "Payment",
        back_populates="loan",
        cascade="all, delete"
    )