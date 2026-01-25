from sqlalchemy import Column, String
from sqlalchemy.orm import relationship
from ..session import Base

class Customer(Base):
    __tablename__ = 'customers'
    id = Column(String, primary_key=True) # UUID
    purchases = relationship("Purchase", back_populates="customer")