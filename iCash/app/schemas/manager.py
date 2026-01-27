from pydantic import BaseModel
from typing import List
from uuid import UUID

class UniqueCustomersResponse(BaseModel):
    unique_customers: int

class LoyalCustomersResponse(BaseModel):
    loyal_customers: List[UUID]

class TopProductItem(BaseModel):
    name: str
    sales_count: int
    rank: int

class TopProductsResponse(BaseModel):
    top_products: List[TopProductItem]