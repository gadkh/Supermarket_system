from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, desc
from ..db.models.customer import Customer
from ..db.models.purchase import Purchase, purchase_items
from ..db.models.product import Product


async def get_unique_customers_count(db: AsyncSession):
    return await db.scalar(select(func.count(Customer.id)))

async def get_loyal_customers(db: AsyncSession, limit: int = 20, offset: int = 0):
    query = (
        select(Purchase.customer_id)
        .group_by(Purchase.customer_id)
        .having(func.count(Purchase.id) >= 3)
        .limit(limit)
        .offset(offset)
    )
    result = await db.execute(query)
    return result.scalars().all()

async def get_top_products_dense(db: AsyncSession, top_n: int = 3):
    subquery = (
        select(
            Product.name,
            func.count(purchase_items.c.product_id).label("sales_count"),
            func.dense_rank().over(
                order_by=desc(func.count(purchase_items.c.product_id))
            ).label("rank")
        )
        .join(purchase_items)
        .group_by(Product.id)
        .subquery()
    )

    query = (
        select(subquery)
        .where(subquery.c.rank <= top_n)
        .order_by(subquery.c.rank)
    )

    result = await db.execute(query)
    return [dict(row._mapping) for row in result.all()]