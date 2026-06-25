from datetime import datetime, timezone

from ingestion.schemas import CapturedEvent, CaptureEventRequest


def test_captured_event_defaults_to_demo_project() -> None:
    event = CapturedEvent.from_request(
        CaptureEventRequest(event="$pageview", distinct_id="user-1")
    )

    assert event.project_id == "demo"
    assert event.event == "$pageview"
    assert event.distinct_id == "user-1"
    assert event.properties == {}
    assert event.timestamp.tzinfo == timezone.utc


def test_captured_event_normalizes_naive_timestamp_to_utc() -> None:
    event = CapturedEvent.from_request(
        CaptureEventRequest(
            event="signup",
            distinct_id="user-1",
            timestamp=datetime(2026, 1, 1, 12, 0, 0),
        )
    )

    assert event.timestamp.tzinfo == timezone.utc
