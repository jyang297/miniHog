import clickhouse_connect

from common.config import settings
from products.analytics.queries import trends_sql
from products.analytics.schemas import TrendPoint, TrendsResponse


class AnalyticsService:
    def __init__(self) -> None:
        self._client = clickhouse_connect.get_client(
            host=settings.clickhouse_host,
            port=settings.clickhouse_port,
            database=settings.clickhouse_database,
        )

    def trends(self, project_id: str, event: str) -> TrendsResponse:
        result = self._client.query(
            trends_sql(),
            parameters={"project_id": project_id, "event": event},
        )
        points = [TrendPoint(date=row[0], count=row[1]) for row in result.result_rows]
        return TrendsResponse(project_id=project_id, event=event, points=points)
