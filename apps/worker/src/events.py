from datetime import datetime
from typing import Any

from pydantic import BaseModel


class CapturedEvent(BaseModel):
    event_id: str
    project_id: str
    event: str
    distinct_id: str
    properties: dict[str, Any]
    timestamp: datetime
