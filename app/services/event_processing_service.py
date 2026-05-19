from app.core.logger import logger

from app.db.models.event import Event
from app.db.models.notification import Notification

from app.db.repositories.event_repository import EventRepository
from app.db.repositories.notification_repository import (
    NotificationRepository
)

from app.services.rule_engine import RuleEngine

from app.ai.ollama_provider import OllamaProvider

from app.services.ai_filter_service import (
    AIFilterService
)

from app.services.priority_service import (
    PriorityService
)

from app.services.deduplication_service import (
    DeduplicationService
)

from app.utils.rate_limiter import RateLimiter


class EventProcessingService:
    """
    Processes pending events.
    """

    def __init__(
            self,
            event_repository: EventRepository,
            notification_repository: NotificationRepository,
            rule_engine: RuleEngine
    ):
        self.event_repository = event_repository

        self.notification_repository = (
            notification_repository
        )

        self.rule_engine = rule_engine

        self.ai_filter_service = (
            AIFilterService(
                ai_provider=OllamaProvider()
            )
        )

        self.priority_service = PriorityService()

        self.deduplication_service = (
            DeduplicationService()
        )

        self.notification_rate_limiter = (
            RateLimiter(
                max_calls=5,
                period_seconds=60
            )
        )

    def process(self, event: Event) -> None:
        """
        Process one event from the queue.
        """

        logger.info(f"Processing event: {event.id}")

        try:
            self.event_repository.mark_processing(event)

            should_alert = self.rule_engine.should_alert(event)

            if self.deduplication_service.should_suppress(
                    event
            ):
                logger.warning(
                    f"Suppressed duplicate event: {event.id}"
                )

                self.event_repository.mark_processed(event)

                return

            ai_result = self.ai_filter_service.classify(
                event
            )

            priority_score = self.priority_service.score(
                severity=event.severity,
                ai_priority=ai_result["priority"]
            )

            event.priority_score = priority_score

            logger.info(
                f"Priority score calculated: "
                f"event_id={event.id}, "
                f"score={priority_score}"
            )

            if should_alert:

                logger.info(
                    f"Alert triggered for event: {event.id}"
                )

                rate_limit_key = (
                    f"{event.source}:{event.event_type}"
                )

                allowed = (
                    self.notification_rate_limiter.allow(
                        rate_limit_key
                    )
                )

                if not allowed:
                    logger.warning(
                        f"Notification rate limit exceeded "
                        f"for key: {rate_limit_key}"
                    )

                    self.event_repository.mark_processed(event)

                    return

                # =========================
                # Create Email Notification
                # =========================
                email_notification = Notification(
                    event_id=event.id,
                    channel="email",
                    recipient="admin@example.com",
                    message=(
                        f"[{event.severity.upper()}] "
                        f"{event.event_type} "
                        f"from {event.source}"
                    ),
                    status="pending"
                )

                self.notification_repository.create(
                    email_notification
                )

                # =========================
                # Create Slack Notification
                # =========================
                slack_notification = Notification(
                    event_id=event.id,
                    channel="slack",
                    recipient="engineering-team",
                    message=(
                        f"[{event.severity.upper()}] "
                        f"{event.event_type} "
                        f"from {event.source}"
                    ),
                    status="pending"
                )

                self.notification_repository.create(
                    slack_notification
                )

                logger.info(
                    f"Notifications created for event: {event.id}"
                )

            else:

                logger.info(
                    f"Event ignored by rules: {event.id}"
                )

            self.event_repository.mark_processed(event)

        except Exception as error:

            logger.error(
                f"Event processing failed: "
                f"event_id={event.id}, error={error}"
            )

            self.event_repository.mark_failed(event)