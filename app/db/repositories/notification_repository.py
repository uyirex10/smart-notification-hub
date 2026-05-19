from app.db.models.notification import Notification
from app.db.repositories.base_repository import BaseRepository
from datetime import datetime
from sqlalchemy import or_


class NotificationRepository(BaseRepository):

    def mark_for_retry(
            self,
            notification: Notification,
            scheduled_for
    ) -> Notification:
        """
        Schedule notification retry.
        """

        notification.status = "pending"
        notification.scheduled_for = scheduled_for

        self.db.commit()
        self.db.refresh(notification)

        return notification
    def create(self, notification: Notification) -> Notification:
        self.db.add(notification)
        self.db.commit()
        self.db.refresh(notification)

        return notification

    def get_pending_notifications(self, limit: int = 100) -> list[Notification]:
        return (
            self.db.query(Notification)
            .filter(Notification.status == "pending")
            .filter(
                or_(
                    Notification.scheduled_for == None,
                    Notification.scheduled_for <= datetime.utcnow()
                )
            )
            .order_by(Notification.created_at.asc())
            .limit(limit)
            .all()
        )

    def update_status(
        self,
        notification: Notification,
        status: str
    ) -> Notification:
        notification.status = status

        self.db.commit()
        self.db.refresh(notification)

        return notification