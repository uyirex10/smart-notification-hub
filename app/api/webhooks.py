from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db

from app.db.repositories.event_repository import (
    EventRepository
)

from app.schemas.event_schema import (
    EventCreateSchema,
    EventResponseSchema
)

from app.services.event_ingestion_service import (
    EventIngestionService
)

router = APIRouter(
    prefix="/webhooks",
    tags=["Webhooks"]
)


@router.post(
    "/event",
    response_model=EventResponseSchema
)
def receive_event(
    payload: EventCreateSchema,
    db: Session = Depends(get_db)
):

    repository = EventRepository(db)

    service = EventIngestionService(repository)

    event = service.ingest(payload)

    return EventResponseSchema(
        id=event.id,
        status=event.status
    )