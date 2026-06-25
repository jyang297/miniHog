from fastapi import APIRouter, Query, Request

from products.analytics.schemas import TrendsResponse

router = APIRouter(prefix="/api/projects/{project_id}/insights", tags=["analytics"])


@router.get("/trends", response_model=TrendsResponse)
def get_trends(
    project_id: str,
    request: Request,
    event: str = Query(default="$pageview", min_length=1, max_length=256),
) -> TrendsResponse:
    return request.app.state.analytics_service.trends(project_id=project_id, event=event)
