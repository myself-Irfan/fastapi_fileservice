from fastapi import APIRouter

from app.healthapp.routers.health import router as health_router


router = APIRouter(
    prefix="/health",
    tags=["Health"],
    include_in_schema=False,
)
router.include_router(health_router)
