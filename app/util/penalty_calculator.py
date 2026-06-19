from datetime import date

DEFAULT_PENALTY_PERCENT = 2


def calculate_overdue_days(due_date: date) -> int:
    if date.today() <= due_date:
        return 0

    return (date.today() - due_date).days


def calculate_penalty(
    emi_amount: float,
    overdue_days: int
) -> float:

    if overdue_days <= 0:
        return 0.0

    penalty = (
        emi_amount *
        DEFAULT_PENALTY_PERCENT / 100
    )

    return round(penalty, 2)


def total_due_amount(
    emi_amount: float,
    penalty_amount: float
) -> float:

    return round(
        emi_amount + penalty_amount,
        2
    )