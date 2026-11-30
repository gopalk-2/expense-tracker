import logging
from fastapi import FastAPI, Depends , HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from app.core.config import settings
from app.db.session import get_db
logger=logging.getLogger(__name__)

#create a fastapi app
app=FastAPI(
    title="Expense Tracker API",
    description="Personal expense management application",
    version="1.0.0"
)
#create a route that returns a simple "Hello World" message
@app.get("/health",tags=["health"])
def health_check():
    return {
        "status": "ok",
        "message": "API is running"
    }

@app.get("/ready", tags=["Health"])
def readiness_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "ready",
            "database": "connected",
        }

    except SQLAlchemyError:
        logger.exception("Database readiness check failed")

        raise HTTPException(
            status_code=503,
            detail="Database unavailable",
        )