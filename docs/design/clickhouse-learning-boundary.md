# ClickHouse Learning Boundary

Do not learn all of ClickHouse before implementing `miniPostHog`.

For the first analytics slice, ClickHouse is only responsible for analytical event
storage and simple aggregations.

## Required Concepts

Understand these:

- ClickHouse is a column-oriented analytical database.
- `events` is append-only for the first version.
- `MergeTree` is the basic table engine to use.
- `ORDER BY (project_id, event, timestamp)` controls physical data organization.
- `INSERT INTO` writes captured events.
- `count()` and `GROUP BY` power simple analytics.
- `toDate(timestamp)` supports daily trends.

## First Events Table

```sql
CREATE TABLE events (
    project_id String,
    event String,
    distinct_id String,
    properties String,
    timestamp DateTime64(3),
    ingested_at DateTime64(3)
)
ENGINE = MergeTree
ORDER BY (project_id, event, timestamp);
```

## First Trends Query

```sql
SELECT
  toDate(timestamp) AS date,
  count() AS count
FROM events
WHERE project_id = {project_id:String}
  AND event = {event:String}
GROUP BY date
ORDER BY date;
```

## Defer These Topics

Do not spend time on these until there is a working vertical slice:

- Clusters.
- Replication.
- Distributed tables.
- Kafka Engine.
- Materialized views.
- Projections.
- TTL.
- Complex JSON querying.
- ClickHouse Keeper.
- High availability.
- Performance tuning.
