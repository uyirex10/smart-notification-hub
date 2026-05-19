import time

from app.core.logger import logger
from app.db.database import SessionLocal
from app.db.repositories.event_repository import EventRepository
from app.services.event_processing_service import EventProcessingService
from app.services.rule_engine import RuleEngine


def run_event_worker(poll_interval: int = 5):
    """
    Continuously poll pending events and process them.

    This is our first DB-backed queue worker.
    """

    logger.info("Event worker started")

    while True:
        db = SessionLocal()

        try:
            event_repository = EventRepository(db)
            rule_engine = RuleEngine()

            from app.db.repositories.notification_repository import (
                NotificationRepository
            )

            notification_repository = NotificationRepository(db)

            processing_service = EventProcessingService(
                event_repository=event_repository,
                notification_repository=notification_repository,
                rule_engine=rule_engine
            )

            pending_events = event_repository.get_pending_events(limit=50)

            if not pending_events:
                logger.info("No pending events found")

            for event in pending_events:
                processing_service.process(event)

        except Exception as error:
            logger.error(f"Event worker failed: {error}")

        finally:
            db.close()

        time.sleep(poll_interval)


if __name__ == "__main__":
    run_event_worker()

