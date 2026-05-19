import uuid
from datetime import datetime

from sqlalchemy import (
    Column,
    String,
    Boolean,
    DateTime,
    JSON
)

from app.db.database import Base


class AlertRule(Base):
    __tablename__ = "alert_rules"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))

    name = Column(String, nullable=False)

    source = Column(String, nullable=True)

    event_type = Column(String, nullable=True)

    severity = Column(String, nullable=True)

    channels = Column(JSON, nullable=False)

    conditions = Column(JSON, nullable=True)

    enabled = Column(Boolean, default=True)

    created_at = Column(DateTime, default=datetime.utcnow)