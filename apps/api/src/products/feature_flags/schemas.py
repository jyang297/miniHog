from pydantic import BaseModel


class FeatureFlagPlaceholderResponse(BaseModel):
    project_id: str
    status: str
    flags: list[dict]
    message: str
