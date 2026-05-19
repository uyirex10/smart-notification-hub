from datetime import datetime

from app.channels.email import EmailChannel
from app.channels.slack import SlackChannel

from app.core.config import settings
from app.core.logger import logger

from app.db.models.delivery_attempt import (
    DeliveryAttempt
)

from app.db.models.notification import Notification

from app.db.repositories.delivery_repository import (
    DeliveryRepository
)

from app.db.repositories.notification_repository import (
    NotificationRepository
)

from app.utils.retry import calculate_next_retry

from app.services.quiet_hours_service import (
    QuietHoursService
)

from app.services.scheduling_service import (
    SchedulingService
)

from app.services.escalation_service import (
    EscalationService
)


class DeliveryService:
    """
    Handles notification delivery and retries.
    """

    def __init__(
        self,
        notification_repository: NotificationRepository,
        delivery_repository: DeliveryRepository
    ):
        self.notification_repository = (
            notification_repository
        )

        self.delivery_repository = (
            delivery_repository
        )

        self.channels = {
            "email": EmailChannel(),
            "slack": SlackChannel()
        }

        self.quiet_hours_service = (
            QuietHoursService()
        )

        self.scheduling_service = (
            SchedulingService()
        )

        self.escalation_service = (
            EscalationService()
        )

    def deliver(
        self,
        notification: Notification
    ) -> None:

        logger.info(
            f"Delivering notification: {notification.id}"
        )

        channel = self.channels.get(
            notification.channel
        )

        if not channel:
            self._handle_failure(
                notification,
                "Unsupported channel"
            )
            return

        attempt_number = (
            self.delivery_repository
            .count_attempts(notification.id)
        ) + 1

        # =========================
        # Quiet Hours Handling
        # =========================
        if self.quiet_hours_service.is_quiet_hours():

            bypass = (
                self.escalation_service
                .should_bypass_quiet_hours(
                    notification.event
                )
            )

            if not bypass:
                scheduled_time = (
                    self.scheduling_service
                    .schedule_for_morning()
                )

                notification.is_delayed = True

                self.notification_repository.mark_for_retry(
                    notification,
                    scheduled_time
                )

                logger.warning(
                    f"Notification delayed due to quiet hours: "
                    f"{notification.id}"
                )

                return

        try:

            self.notification_repository.update_status(
                notification,
                "processing"
            )

            success = channel.send(
                recipient=notification.recipient,
                message=notification.message
            )

            if success:

                notification.status = "sent"
                notification.sent_at = datetime.utcnow()

                self.notification_repository.update_status(
                    notification,
                    "sent"
                )

                self.delivery_repository.create(
                    DeliveryAttempt(
                        notification_id=notification.id,
                        status="sent",
                        error_message=None,
                        attempt_number=attempt_number
                    )
                )

                logger.info(
                    f"Notification sent successfully: "
                    f"{notification.id}"
                )

                return

            self._handle_failure(
                notification,
                "Channel returned failure"
            )

        except Exception as error:

            self._handle_failure(
                notification,
                str(error)
            )

    def _handle_failure(
        self,
        notification: Notification,
        error_message: str
    ) -> None:

        attempt_number = (
            self.delivery_repository
            .count_attempts(notification.id)
        ) + 1

        logger.error(
            f"Notification failed: "
            f"id={notification.id}, "
            f"attempt={attempt_number}, "
            f"error={error_message}"
        )

        self.delivery_repository.create(
            DeliveryAttempt(
                notification_id=notification.id,
                status="failed",
                error_message=error_message,
                attempt_number=attempt_number
            )
        )

        if attempt_number < settings.MAX_DELIVERY_RETRIES:

            next_retry = calculate_next_retry(
                attempt_number
            )

            self.notification_repository.mark_for_retry(
                notification,
                next_retry
            )

            logger.warning(
                f"Retry scheduled for notification "
                f"{notification.id} at {next_retry}"
            )

        else:

            self.notification_repository.update_status(
                notification,
                "failed"
            )

            logger.error(
                f"Notification permanently failed: "
                f"{notification.id}"
            )