from fastapi import APIRouter
from .materials import router as calc_router

router = APIRouter(
    prefix="/v1",
    tags=["v1"]
)

router.include_router(calc_router)
