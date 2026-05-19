from datetime import datetime, timedelta
from typing import Optional

from app.db.models.event import Event
from app.db.repositories.base_repository import BaseRepository


class EventRepository(BaseRepository):

    def create(self, event: Event) -> Event:
        """
        Save event to database.
        """

        self.db.add(event)
        self.db.commit()
        self.db.refresh(event)

        return event

    def get_by_fingerprint(
        self,
        fingerprint: str
    ) -> Optional[Event]:
        """
        Find existing event by fingerprint.
        """

        return (
            self.db.query(Event)
            .filter(Event.fingerprint == fingerprint)
            .first()
        )

    def get_pending_events(
        self,
        limit: int = 100
    ) -> list[Event]:
        """
        Retrieve pending events for workers.
        """

        return (
            self.db.query(Event)
            .filter(Event.status == "pending")
            .order_by(Event.received_at.asc())
            .limit(limit)
            .all()
        )

    def update_status(
        self,
        event: Event,
        status: str
    ) -> Event:
        """
        Generic status updater.
        """

        event.status = status

        self.db.commit()
        self.db.refresh(event)

        return event

    def mark_processing(self, event: Event) -> Event:
        """
        Mark event as processing.
        """

        event.status = "processing"

        self.db.commit()
        self.db.refresh(event)

        return event

    def mark_processed(self, event: Event) -> Event:
        """
        Mark event as processed.
        """

        event.status = "processed"
        event.processed_at = datetime.utcnow()

        self.db.commit()
        self.db.refresh(event)

        return event

    def mark_failed(self, event: Event) -> Event:
        """
        Mark event as failed and increment retry count.
        """

        event.status = "failed"
        event.retry_count += 1

        self.db.commit()
        self.db.refresh(event)

        return event

    def get_recent_similar_events(
            self,
            source: str,
            event_type: str,
            severity: str,
            minutes: int = 10
    ) -> list[Event]:
        threshold = datetime.utcnow() - timedelta(
            minutes=minutes
        )

        return (
            self.db.query(Event)
            .filter(Event.source == source)
            .filter(Event.event_type == event_type)
            .filter(Event.severity == severity)
            .filter(Event.received_at >= threshold)
            .all()
        )