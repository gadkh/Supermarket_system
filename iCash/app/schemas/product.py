from pydantic import BaseModel

class ProductBase(BaseModel):
    product_name: str
    unit_price: float

class ProductRead(ProductBase):
    id: int
    class Config:
        from_attributes = True