from datetime import datetime, timedelta

from app.core.logger import logger
from app.db.models.event import Event


class DeduplicationService:
    """
    Prevent duplicate alerts during cooldown window.
    """

    def __init__(
        self,
        cooldown_minutes: int = 10
    ):
        self.cooldown = timedelta(
            minutes=cooldown_minutes
        )

        self.last_seen = {}

    def should_suppress(
        self,
        event: Event
    ) -> bool:

        key = (
            f"{event.source}:"
            f"{event.event_type}:"
            f"{event.severity}"
        )

        now = datetime.utcnow()

        previous = self.last_seen.get(key)

        if previous and now - previous < self.cooldown:

            logger.warning(
                f"Event suppressed by cooldown: "
                f"{key}"
            )

            return True

        self.last_seen[key] = now

        return False