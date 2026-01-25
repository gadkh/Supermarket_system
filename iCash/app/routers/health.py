from fastapi import APIRouter, status
from ..schemas.health import HealthCheck


router = APIRouter()


@router.get("/alive", status_code=status.HTTP_200_OK, response_model=HealthCheck)
async def alive():
    return HealthCheck(status="OK")
