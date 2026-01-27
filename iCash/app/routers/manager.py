from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from ..db.session import get_db
from ..services.manager_service import get_unique_customers_count, get_loyal_customers, get_top_products_dense
from ..schemas.manager import UniqueCustomersResponse, LoyalCustomersResponse, TopProductsResponse
from .deps import get_current_user_with_scope
import logging
logger = logging.getLogger(__name__)

router = APIRouter(prefix="/manager", tags=["manager"], dependencies=[Depends(get_current_user_with_scope)])

@router.get("/customers/unique-count",
            status_code=status.HTTP_200_OK,
            response_model=UniqueCustomersResponse)
async def unique_customers_count(db: AsyncSession = Depends(get_db)):
    try:
        count = await get_unique_customers_count(db)
        return {"unique_customers": count}
    except Exception as e:
        logger.error("Error fetching unique customers")
        raise HTTPException(status_code=500, detail=f"Error fetching unique customers: {str(e)}")

@router.get("/customers/loyal",
            status_code=status.HTTP_200_OK,
            response_model=LoyalCustomersResponse)
async def loyal_customers(db: AsyncSession = Depends(get_db),
                          limit: int = Query(10, ge=1, le=100),
                          offset: int = Query(0, ge=0)):
    try:
        customers = await get_loyal_customers(db, limit=limit, offset=offset)
        return {"loyal_customers": customers}
    except Exception as e:
        logger.error("Error fetching loyal customers")
        raise HTTPException(status_code=500, detail=f"Error fetching loyal customers: {str(e)}")

@router.get("/products/top-selling",
            status_code=status.HTTP_200_OK,
            response_model=TopProductsResponse)
async def top_selling_products(db: AsyncSession = Depends(get_db)):
    try:
        products = await get_top_products_dense(db)
        return {"top_products": products}
    except Exception as e:
        logger.error("Error fetching top selling products")
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")