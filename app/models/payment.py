from datetime import datetime

from sqlalchemy import (
    Integer,
    Float,
    String,
    DateTime,
    ForeignKey
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship
)

from app.models.base import Base


class Payment(Base):
    __tablename__ = "payments"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    loan_id: Mapped[int] = mapped_column(
        ForeignKey("loans.id"),
        nullable=False
    )

    emi_id: Mapped[int] = mapped_column(
        ForeignKey("emi_schedules.id"),
        nullable=False
    )

    amount_paid: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    penalty_amount: Mapped[float] = mapped_column(
        Float,
        default=0.0,
        nullable=False
    )

    payment_mode: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    transaction_reference: Mapped[str] = mapped_column(
        String(150),
        unique=True,
        nullable=False
    )

    payment_date: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    # Relationships
    loan = relationship(
        "Loan",
        back_populates="payments"
    )

    emi = relationship(
        "EMISchedule",
        back_populates="payments"
    )