from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from ..services.auth_service import create_access_token
from ..schemas.auth import Token
from ..core.config import settings
import logging
logger = logging.getLogger(__name__)

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    if (form_data.username == settings.ADMIN_USERNAME and
            form_data.password == settings.ADMIN_PASSWORD):

        access_token = create_access_token(
            data={"sub": form_data.username, "scopes": ["admin"]}
        )

        return {
            "access_token": access_token,
            "token_type": "bearer"
        }
    logger.error("Invalid username or password")
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid username or password",
        headers={"WWW-Authenticate": "Bearer"},
    )