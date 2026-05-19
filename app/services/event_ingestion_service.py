from app.db.models.event import Event
from app.db.repositories.event_repository import EventRepository
from app.schemas.event_schema import EventCreateSchema
from app.utils.fingerprint import generate_fingerprint

from app.core.logger import logger


class EventIngestionService:

    def __init__(
        self,
        event_repository: EventRepository
    ):
        self.event_repository = event_repository

    def ingest(
        self,
        event_data: EventCreateSchema
    ) -> Event:
        """
        Ingest incoming event safely.
        """

        payload = event_data.model_dump()

        fingerprint = generate_fingerprint(payload)

        existing_event = (
            self.event_repository
            .get_by_fingerprint(fingerprint)
        )

        if existing_event:

            logger.warning(
                f"Duplicate event detected: {fingerprint}"
            )

            return existing_event

        event = Event(
            source=event_data.source,
            event_type=event_data.event_type,
            severity=event_data.severity,
            payload=event_data.payload,
            fingerprint=fingerprint,
            status="pending"
        )

        saved_event = self.event_repository.create(event)

        logger.info(
            f"Event ingested successfully: {saved_event.id}"
        )

        return saved_event