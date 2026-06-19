from typing import Dict


def calculate_emi(
    principal: float,
    annual_rate: float,
    tenure_months: int
) -> float:

    monthly_rate = (
        annual_rate / (12 * 100)
    )

    if monthly_rate == 0:
        return round(
            principal / tenure_months,
            2
        )

    emi = (
        principal
        * monthly_rate
        * ((1 + monthly_rate) ** tenure_months)
    ) / (
        ((1 + monthly_rate) ** tenure_months) - 1
    )

    return round(
        emi,
        2
    )


def calculate_interest(
    balance: float,
    annual_rate: float
) -> float:

    monthly_rate = (
        annual_rate / 12 / 100
    )

    return round(
        balance * monthly_rate,
        2
    )


def calculate_principal_component(
    emi_amount: float,
    interest_amount: float
) -> float:

    return round(
        emi_amount - interest_amount,
        2
    )


def emi_breakdown(
    principal: float,
    annual_rate: float,
    tenure_months: int
) -> Dict:

    emi_amount = calculate_emi(
        principal,
        annual_rate,
        tenure_months
    )

    total_payment = (
        emi_amount * tenure_months
    )

    total_interest = (
        total_payment - principal
    )

    return {
        "loan_amount": principal,
        "emi": emi_amount,
        "total_interest":
            round(
                total_interest,
                2
            ),
        "total_payment":
            round(
                total_payment,
                2
            )
    }