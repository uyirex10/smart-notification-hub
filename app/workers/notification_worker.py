import time

from app.core.logger import logger

from app.db.database import SessionLocal

from app.db.repositories.notification_repository import (
    NotificationRepository
)

from app.db.repositories.delivery_repository import (
    DeliveryRepository
)

from app.services.delivery_service import DeliveryService


def run_notification_worker(
    poll_interval: int = 5
):
    """
    Worker responsible for delivering notifications.
    """

    logger.info("Notification worker started")

    while True:

        db = SessionLocal()

        try:

            notification_repository = (
                NotificationRepository(db)
            )

            delivery_repository = (
                DeliveryRepository(db)
            )

            delivery_service = DeliveryService(
                notification_repository=notification_repository,
                delivery_repository=delivery_repository
            )

            pending_notifications = (
                notification_repository
                .get_pending_notifications(limit=50)
            )

            if not pending_notifications:

                logger.info(
                    "No pending notifications found"
                )

            for notification in pending_notifications:

                delivery_service.deliver(
                    notification
                )

        except Exception as error:

            logger.error(
                f"Notification worker failed: {error}"
            )

        finally:
            db.close()

        time.sleep(poll_interval)


if __name__ == "__main__":
    run_notification_worker()