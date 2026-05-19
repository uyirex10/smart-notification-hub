from sqlalchemy import func
from sqlalchemy.orm import Session

from app.db.models.event import Event
from app.db.models.notification import Notification
from app.db.models.delivery_attempt import DeliveryAttempt
from app.db.repositories.base_repository import BaseRepository


class MetricsRepository(BaseRepository):
    """
    Repository for dashboard and analytics metrics.
    """

    def total_events(self) -> int:
        return self.db.query(func.count(Event.id)).scalar()

    def events_by_status(self) -> list[tuple]:
        return (
            self.db.query(Event.status, func.count(Event.id))
            .group_by(Event.status)
            .all()
        )

    def events_by_source(self) -> list[tuple]:
        return (
            self.db.query(Event.source, func.count(Event.id))
            .group_by(Event.source)
            .all()
        )

    def total_notifications(self) -> int:
        return self.db.query(func.count(Notification.id)).scalar()

    def notifications_by_status(self) -> list[tuple]:
        return (
            self.db.query(Notification.status, func.count(Notification.id))
            .group_by(Notification.status)
            .all()
        )

    def failed_delivery_attempts(self) -> int:
        return (
            self.db.query(func.count(DeliveryAttempt.id))
            .filter(DeliveryAttempt.status == "failed")
            .scalar()
        )