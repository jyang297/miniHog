CREATE TABLE IF NOT EXISTS events (
    project_id String,
    event String,
    distinct_id String,
    properties String,
    timestamp DateTime64(3),
    ingested_at DateTime64(3)
)
ENGINE = MergeTree
ORDER BY (project_id, event, timestamp);
