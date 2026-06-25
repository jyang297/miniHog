import json
from datetime import datetime, timezone

import clickhouse_connect

from config import settings
from events import CapturedEvent


CREATE_EVENTS_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS events (
    project_id String,
    event String,
    distinct_id String,
    properties String,
    timestamp DateTime64(3),
    ingested_at DateTime64(3)
)
ENGINE = MergeTree
ORDER BY (project_id, event, timestamp)
"""


class EventStorage:
    def __init__(self) -> None:
        self._client = clickhouse_connect.get_client(
            host=settings.clickhouse_host,
            port=settings.clickhouse_port,
            database=settings.clickhouse_database,
        )

    def ensure_schema(self) -> None:
        self._client.command(CREATE_EVENTS_TABLE_SQL)

    def insert(self, event: CapturedEvent) -> None:
        self._client.insert(
            "events",
            [
                [
                    event.project_id,
                    event.event,
                    event.distinct_id,
                    json.dumps(event.properties),
                    event.timestamp,
                    datetime.now(timezone.utc),
                ]
            ],
            column_names=[
                "project_id",
                "event",
                "distinct_id",
                "properties",
                "timestamp",
                "ingested_at",
            ],
        )
