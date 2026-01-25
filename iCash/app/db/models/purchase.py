from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Table
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..session import Base

purchase_items = Table(
    'purchase_items',
    Base.metadata,
    Column('purchase_id', Integer, ForeignKey('purchases.id'), primary_key=True),
    Column('product_id', Integer, ForeignKey('products.id'), primary_key=True)
)


class Purchase(Base):
    __tablename__ = 'purchases'
    id = Column(Integer, primary_key=True, autoincrement=True)
    supermarket_id = Column(String, nullable=False)
    customer_id = Column(String, ForeignKey('customers.id'))
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    total_amount = Column(Float)

    customer = relationship("Customer", back_populates="purchases")
    items = relationship("Product", secondary=purchase_items)