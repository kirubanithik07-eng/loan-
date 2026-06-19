import logging
from datetime import datetime

logger = logging.getLogger(__name__)


def send_email(
    to_email: str,
    subject: str,
    message: str
):
    """
    Email simulation
    """

    logger.info(
        f"""
        EMAIL SENT
        ----------------
        To: {to_email}
        Subject: {subject}
        Message: {message}
        Time: {datetime.utcnow()}
        """
    )

    return {
        "status": "success",
        "type": "email",
        "recipient": to_email
    }


def send_sms(
    mobile_number: str,
    message: str
):
    """
    SMS simulation
    """

    logger.info(
        f"""
        SMS SENT
        ----------------
        To: {mobile_number}
        Message: {message}
        Time: {datetime.utcnow()}
        """
    )

    return {
        "status": "success",
        "type": "sms",
        "recipient": mobile_number
    }


def loan_approved_notification(
    customer_email: str,
    loan_id: int
):
    return send_email(
        to_email=customer_email,
        subject="Loan Approved",
        message=(
            f"Your Loan #{loan_id} "
            f"has been approved."
        )
    )


def loan_rejected_notification(
    customer_email: str,
    loan_id: int
):
    return send_email(
        to_email=customer_email,
        subject="Loan Rejected",
        message=(
            f"Your Loan #{loan_id} "
            f"has been rejected."
        )
    )


def loan_disbursed_notification(
    customer_email: str,
    loan_id: int,
    amount: float
):
    return send_email(
        to_email=customer_email,
        subject="Loan Disbursed",
        message=(
            f"Loan #{loan_id} "
            f"Amount ₹{amount} "
            f"has been disbursed."
        )
    )


def emi_due_notification(
    customer_email: str,
    emi_amount: float,
    due_date
):
    return send_email(
        to_email=customer_email,
        subject="EMI Due Reminder",
        message=(
            f"EMI Amount ₹{emi_amount} "
            f"is due on {due_date}"
        )
    )


def overdue_notification(
    customer_email: str,
    emi_amount: float,
    penalty_amount: float
):
    return send_email(
        to_email=customer_email,
        subject="Overdue EMI Alert",
        message=(
            f"Pending EMI ₹{emi_amount}. "
            f"Penalty Applied ₹{penalty_amount}"
        )
    )


def payment_success_notification(
    customer_email: str,
    amount: float
):
    return send_email(
        to_email=customer_email,
        subject="Payment Successful",
        message=(
            f"Payment of ₹{amount} "
            f"received successfully."
        )
    )