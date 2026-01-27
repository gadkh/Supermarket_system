from pydantic import BaseModel, Field
from datetime import datetime
from uuid import UUID
from typing import List, Optional
from enum import Enum

class SupermarketID(str, Enum):
    SMKT001 = "SMKT001"
    SMKT002 = "SMKT002"
    SMKT003 = "SMKT003"

    def __str__(self):
        return self.value

class PurchaseCreate(BaseModel):
    supermarket_id: SupermarketID = Field(..., description="Choose from list of supermarkets")
    user_id: Optional[UUID] = None
    items_list: List[str] = Field(..., description="Choose from list of 10 products")

class PurchaseResponse(BaseModel):
    supermarket_id: SupermarketID
    customer_id: UUID
    timestamp: datetime
    total_amount: float
