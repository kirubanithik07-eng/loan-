import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.middleware.audit_middleware import AuditMiddleware

from app.api.auth import router as auth_router
from app.api.loans import router as loans_router
from app.api.approvals import router as approvals_router
from app.api.emi import router as emi_router
from app.api.payments import router as payments_router
from app.api.reports import router as reports_router

from app.core.database import engine
from app.models.base import Base

# Create tables
Base.metadata.create_all(bind=engine)

# Logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

app = FastAPI(
    title="Loan Management & EMI Tracking System",
    description="FastAPI Backend for Loan Processing, EMI Tracking and Reports",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Audit Middleware
app.add_middleware(AuditMiddleware)

# Routers
app.include_router(auth_router)
app.include_router(loans_router)
app.include_router(approvals_router)
app.include_router(emi_router)
app.include_router(payments_router)
app.include_router(reports_router)


@app.get("/", tags=["Health"])
def root():
    return {
        "status": "success",
        "message": "Loan Management API Running"
    }


@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "healthy"
    }