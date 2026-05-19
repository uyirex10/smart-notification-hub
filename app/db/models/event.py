import uuid
from datetime import datetime

from sqlalchemy import (
    Column,
    String,
    DateTime,
    JSON,
    Integer,
    Index
)

from app.db.database import Base


class Event(Base):
    __tablename__ = "events"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))

    source = Column(String, nullable=False, index=True)

    event_type = Column(String, nullable=False, index=True)

    severity = Column(String, nullable=False, index=True)

    fingerprint = Column(String, nullable=False, index=True)

    payload = Column(JSON, nullable=False)

    status = Column(String, nullable=False, default="pending", index=True)

    retry_count = Column(Integer, nullable=False, default=0)

    received_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    processed_at = Column(DateTime, nullable=True)

    priority_score = Column(Integer, default=1)


# Composite indexes for common queries
Index("idx_event_status_received", Event.status, Event.received_at)
Index("idx_event_fingerprint_status", Event.fingerprint, Event.status)