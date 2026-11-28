from fastapi import APIRouter

from app.healthapp.dependencies import DependsHealthService
from app.healthapp.exceptions import ServiceUnavailableException
from app.healthapp.model import HealthOut

# polled by probes (Docker HEALTHCHECK, k8s, CI smoke test) with no credentials: keep these unauthenticated
router = APIRouter()


@router.get("/live", response_model=HealthOut)
def live() -> HealthOut:
    return HealthOut(status="ok")


@router.get("/ready", response_model=HealthOut)
def ready(health_service: DependsHealthService) -> HealthOut:
    if not health_service.is_db_ready():
        raise ServiceUnavailableException("database unavailable")
    return HealthOut(status="ok")
