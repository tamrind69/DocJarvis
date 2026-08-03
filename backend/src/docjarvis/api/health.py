from docjarvis.api import get_status
from fastapi import APIRouter

from docjarvis.schemas.health import HealthResponse
from docjarvis.services.health import check_health
router = APIRouter()


@router.get("/health")
def health_check() -> HealthResponse:
    return HealthResponse(
        status=check_health(),
        version="1.0.0"
    )