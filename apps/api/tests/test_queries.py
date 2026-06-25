from products.analytics.queries import trends_sql


def test_trends_sql_uses_clickhouse_parameters() -> None:
    sql = trends_sql()

    assert "FROM events" in sql
    assert "project_id = {project_id:String}" in sql
    assert "event = {event:String}" in sql
    assert "GROUP BY date" in sql
    assert "ORDER BY date" in sql
