from datetime import datetime, timezone
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field


class CaptureEventRequest(BaseModel):
    project_id: str = Field(default="demo", min_length=1, max_length=128)
    event: str = Field(min_length=1, max_length=256)
    distinct_id: str = Field(min_length=1, max_length=256)
    properties: dict[str, Any] = Field(default_factory=dict)
    timestamp: datetime | None = None


class CaptureAcceptedResponse(BaseModel):
    status: str
    event_id: str


class CapturedEvent(BaseModel):
    event_id: str = Field(default_factory=lambda: str(uuid4()))
    project_id: str
    event: str
    distinct_id: str
    properties: dict[str, Any]
    timestamp: datetime

    @classmethod
    def from_request(cls, request: CaptureEventRequest) -> "CapturedEvent":
        timestamp = request.timestamp or datetime.now(timezone.utc)
        if timestamp.tzinfo is None:
            timestamp = timestamp.replace(tzinfo=timezone.utc)

        return cls(
            project_id=request.project_id,
            event=request.event,
            distinct_id=request.distinct_id,
            properties=request.properties,
            timestamp=timestamp.astimezone(timezone.utc),
        )
