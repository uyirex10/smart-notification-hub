from app.db.models.delivery_attempt import DeliveryAttempt
from app.db.repositories.base_repository import BaseRepository
from sqlalchemy import func


class DeliveryRepository(BaseRepository):

    def create(self, attempt: DeliveryAttempt) -> DeliveryAttempt:
        self.db.add(attempt)
        self.db.commit()
        self.db.refresh(attempt)

        return attempt

    def count_attempts(
            self,
            notification_id: str
    ) -> int:
        """
        Count delivery attempts for notification.
        """

        return (
            self.db.query(func.count(DeliveryAttempt.id))
            .filter(
                DeliveryAttempt.notification_id == notification_id
            )
            .scalar()
        )