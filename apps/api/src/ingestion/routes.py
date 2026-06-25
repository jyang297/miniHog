from fastapi import APIRouter, Request

from ingestion.schemas import CaptureAcceptedResponse, CapturedEvent, CaptureEventRequest

router = APIRouter()


@router.post("/capture", response_model=CaptureAcceptedResponse, status_code=202)
async def capture_event(payload: CaptureEventRequest, request: Request) -> CaptureAcceptedResponse:
    event = CapturedEvent.from_request(payload)
    await request.app.state.event_producer.publish(event)
    return CaptureAcceptedResponse(status="accepted", event_id=event.event_id)
