from typing import Optional

from pydantic import BaseModel


class EventCreateSchema(BaseModel):
    source: str
    event_type: str
    severity: str
    payload: dict


class EventResponseSchema(BaseModel):
    id: str
    status: str