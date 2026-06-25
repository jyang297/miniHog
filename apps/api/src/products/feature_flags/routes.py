from fastapi import APIRouter

from products.feature_flags.schemas import FeatureFlagPlaceholderResponse

router = APIRouter(prefix="/api/projects/{project_id}/feature_flags", tags=["feature_flags"])


@router.get("", response_model=FeatureFlagPlaceholderResponse)
def list_feature_flags(project_id: str) -> FeatureFlagPlaceholderResponse:
    return FeatureFlagPlaceholderResponse(
        project_id=project_id,
        status="placeholder",
        flags=[],
        message="Feature Flags product shell is registered. CRUD and evaluation arrive in a later slice.",
    )
