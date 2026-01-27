from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..db.models.purchase import Purchase
from ..db.models.product import Product
from ..schemas.purchase import PurchaseCreate
from ..services.consumer_service import get_customer_by_id, add_customer
from uuid import uuid4
from datetime import datetime


async def get_purchase_history(db: AsyncSession, limit: int = 20, offset: int = 0):
    result = await db.execute(
        select(Purchase).order_by(Purchase.timestamp.desc()).limit(limit).offset(offset)
    )
    return result.scalars().all()

async def process_checkout(db: AsyncSession, data: PurchaseCreate):
    customer_id = str(data.user_id) if data.user_id else str(uuid4())
    customer = await get_customer_by_id(db, customer_id)
    if not customer:
        customer = await add_customer(db, customer_id)
    if not data.items_list:
        raise ValueError("No items in the list")
    result = await db.execute(select(Product).where(Product.name.in_(data.items_list)))
    products = result.scalars().all()
    if len(products) == 0:
        raise ValueError("Invalid items")
    total_amount = sum(p.price for p in products)
    new_purchase = Purchase(
        supermarket_id=data.supermarket_id,
        customer_id=customer.id,
        timestamp=datetime.now(),
        total_amount=total_amount
    )
    for prod in products:
        new_purchase.items.append(prod)
    db.add(new_purchase)
    await db.commit()
    await db.flush()
    return new_purchase