from sqlalchemy.ext.asyncio import AsyncSession
from ..db.models.customer import Customer
from sqlalchemy import select

async def get_all_customers(db: AsyncSession):
    result = await db.execute(select(Customer))
    return result.scalars().all()

async def get_customer_by_id(db: AsyncSession, customer_id: str):
    result = await db.execute(select(Customer).where(Customer.id == customer_id))
    return result.scalars().first()


async def add_customer(db: AsyncSession, customer_id: str):
    new_customer = Customer(id=customer_id)
    db.add(new_customer)
    await db.commit()
    await db.flush()
    return new_customer