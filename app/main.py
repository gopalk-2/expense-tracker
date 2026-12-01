import logging

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.api.v1.router import api_router
from app.core.config import settings
from app.core.exception_handlers import register_exception_handlers
from app.db.session import get_db


logger = logging.getLogger(__name__)

app = FastAPI(
    title=settings.APP_NAME,
    description="Personal expense management application",
    version="1.0.0",
)


register_exception_handlers(app)

app.include_router(api_router)


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "healthy"}


@app.get("/ready", tags=["Health"])
def readiness_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "ready",
            "database": "connected",
        }

    except SQLAlchemyError:
        logger.error("Database readiness check failed")

        raise HTTPException(
            status_code=503,
            detail="Database unavailable",
        )