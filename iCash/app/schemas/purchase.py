from pydantic import BaseModel, Field
from datetime import datetime
from uuid import UUID
from typing import List

class PurchaseCreate(BaseModel):
    supermarket_id: str
    user_id: UUID
    items_list: List[str]
    total_amount: float
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class PurchaseCSV(BaseModel):
    supermarket_id: str
    timestamp: datetime
    user_id: UUID
    items_list: str  # ב-CSV זה מגיע כ-"milk,bread"
    total_amount: float