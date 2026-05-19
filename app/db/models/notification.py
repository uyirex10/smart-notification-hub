import uuid
from datetime import datetime

from sqlalchemy import (
    Column,
    String,
    DateTime,
    ForeignKey,
    Text
)

from sqlalchemy.orm import relationship

from app.db.database import Base

from sqlalchemy import Boolean


class Notification(Base):
    __tablename__ = "notifications"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))

    event_id = Column(
        String,
        ForeignKey("events.id"),
        nullable=False
    )

    channel = Column(String, nullable=False)

    recipient = Column(String, nullable=False)

    status = Column(
        String,
        nullable=False,
        default="pending",
        index=True
    )

    message = Column(Text, nullable=False)

    scheduled_for = Column(DateTime, nullable=True)

    sent_at = Column(DateTime, nullable=True)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    is_delayed = Column(Boolean, default=False)

    event = relationship("Event")

    delivery_attempts = relationship(
        "DeliveryAttempt",
        back_populates="notification",
        cascade="all, delete-orphan"
    )