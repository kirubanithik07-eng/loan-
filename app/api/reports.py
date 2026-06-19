from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import require_admin

from app.services.report_service import (
    loan_summary,
    collection_report,
    overdue_report
)

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


@router.get("/loan-summary")
def summary(
    db: Session = Depends(get_db),
    current_user=Depends(require_admin)
):
    return loan_summary(db)


@router.get("/collections")
def collections(
    db: Session = Depends(get_db),
    current_user=Depends(require_admin)
):
    return collection_report(db)


@router.get("/overdue")
def overdue(
    db: Session = Depends(get_db),
    current_user=Depends(require_admin)
):
    return overdue_report(db)