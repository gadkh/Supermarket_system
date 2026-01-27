from fastapi import APIRouter, status, HTTPException,Depends
from ..schemas.health import HealthCheck, PingResponse
from ..db.session import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from ..services.health_service import is_db_online
import logging
logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/alive", status_code=status.HTTP_200_OK, response_model=HealthCheck)
async def alive():
    return HealthCheck(status="OK")

@router.get("/ping", response_model=PingResponse)
async def get_readiness(db: AsyncSession = Depends(get_db)):
    is_online = await is_db_online(db)
    if not is_online:
        logger.error("DB connection is failed")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="DB connection is failed"
        )
    return PingResponse(status="pong", db="connected", env="dev")
