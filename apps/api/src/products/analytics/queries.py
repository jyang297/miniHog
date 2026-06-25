TRENDS_SQL = """
SELECT
    toDate(timestamp) AS date,
    count() AS count
FROM events
WHERE project_id = {project_id:String}
  AND event = {event:String}
GROUP BY date
ORDER BY date
"""


def trends_sql() -> str:
    return TRENDS_SQL.strip()
