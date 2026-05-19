from datetime import datetime, timedelta

from app.core.logger import logger


class SchedulingService:
    """
    Handles deferred notification scheduling.
    """

    def schedule_for_morning(self) -> datetime:

        now = datetime.utcnow()

        scheduled = now.replace(
            hour=7,
            minute=0,
            second=0,
            microsecond=0
        )

        # If already past 7AM UTC,
        # schedule next day
        if now.hour >= 7:
            scheduled += timedelta(days=1)

        logger.info(
            f"Notification scheduled for: {scheduled}"
        )

        return scheduled