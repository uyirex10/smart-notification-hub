from collections import defaultdict

from app.db.models.event import Event


class EventBatchingService:
    """
    Groups similar events together.
    """

    def batch(
        self,
        events: list[Event]
    ) -> dict:

        grouped = defaultdict(list)

        for event in events:

            key = (
                f"{event.source}:"
                f"{event.event_type}:"
                f"{event.severity}"
            )

            grouped[key].append(event)

        return grouped