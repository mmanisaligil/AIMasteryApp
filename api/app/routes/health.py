from fastapi import APIRouter
from ..schemas import HealthResponse

router = APIRouter(tags=["health"])


@router.get("/healthz", response_model=HealthResponse)
def healthz():
    return HealthResponse(status="ok")


@router.get("/readyz", response_model=HealthResponse)
def readyz():
    return HealthResponse(status="ready")
