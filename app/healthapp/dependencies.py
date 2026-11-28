from fastapi import Depends
from typing import Annotated

from app.database.core import DbSession
from app.healthapp.service import HealthService


def get_health_service(db: DbSession) -> HealthService:
    return HealthService(db=db)


DependsHealthService = Annotated[HealthService, Depends(get_health_service)]
