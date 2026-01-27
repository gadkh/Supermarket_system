from fastapi import APIRouter, status, HTTPException, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from ..db.session import get_db
from ..schemas.purchase import PurchaseResponse, PurchaseCreate
from ..services.purchase_service import get_purchase_history, process_checkout
import logging
logger = logging.getLogger(__name__)

router = APIRouter(prefix="/purchase", tags=["purchase"])

@router.get("/history", status_code=status.HTTP_200_OK, response_model=list[PurchaseResponse])
async def purchase_history(db: AsyncSession = Depends(get_db),
                           limit: int = Query(10, ge=1, le=100),
                           offset: int = Query(0, ge=0)):
    try:
        result = await get_purchase_history(db, limit=limit, offset=offset)
        return result
    except Exception as e:
        await db.rollback()
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {e}")

@router.post("/checkout", status_code=status.HTTP_201_CREATED, response_model=PurchaseResponse)
async def checkout(data: PurchaseCreate, db: AsyncSession = Depends(get_db)):
    try:
        purchase = await process_checkout(db, data)
        return purchase
    except ValueError as e:
        await db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

    except Exception as e:
        await db.rollback()
        logger.info(f"Unexpected error: {e}")
        raise HTTPException(status_code=500, detail=f"An internal server error occurred: {str(e)}")