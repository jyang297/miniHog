from datetime import date

from pydantic import BaseModel


class TrendPoint(BaseModel):
    date: date
    count: int


class TrendsResponse(BaseModel):
    project_id: str
    event: str
    points: list[TrendPoint]
