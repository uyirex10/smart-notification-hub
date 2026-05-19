from fastapi import FastAPI

from app.core.logger import logger
from app.core.config import settings

from app.api.webhooks import router as webhook_router

from app.api.metrics import router as metrics_router

from app.api.health import router as health_router

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.APP_DEBUG
)
app.include_router(webhook_router)
app.include_router(metrics_router)
app.include_router(health_router)


@app.get("/")
def root():
    logger.info("Health check endpoint called")

    return {
        "status": "healthy",
        "app": settings.APP_NAME,
        "environment": settings.APP_ENV
    }

@app.on_event("startup")
def startup_event():

    logger.info(
        "Smart Notification Hub starting..."
    )


@app.on_event("shutdown")
def shutdown_event():

    logger.info(
        "Smart Notification Hub shutting down..."
    )