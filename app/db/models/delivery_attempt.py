import uuid
from datetime import datetime

from sqlalchemy import (
    Column,
    String,
    DateTime,
    Integer,
    ForeignKey,
    Text
)

from sqlalchemy.orm import relationship

from app.db.database import Base


class DeliveryAttempt(Base):
    __tablename__ = "delivery_attempts"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))

    notification_id = Column(
        String,
        ForeignKey("notifications.id"),
        nullable=False
    )

    status = Column(String, nullable=False)

    error_message = Column(Text, nullable=True)

    attempt_number = Column(Integer, nullable=False)

    attempted_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    notification = relationship(
        "Notification",
        back_populates="delivery_attempts"
    )