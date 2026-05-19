from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db.repositories.metrics_repository import MetricsRepository

router = APIRouter(
    prefix="/metrics",
    tags=["Metrics"]
)


@router.get("/summary")
def get_metrics_summary(
    db: Session = Depends(get_db)
):
    repository = MetricsRepository(db)

    return {
        "total_events": repository.total_events(),
        "events_by_status": dict(repository.events_by_status()),
        "events_by_source": dict(repository.events_by_source()),
        "total_notifications": repository.total_notifications(),
        "notifications_by_status": dict(repository.notifications_by_status()),
        "failed_delivery_attempts": repository.failed_delivery_attempts()
    }