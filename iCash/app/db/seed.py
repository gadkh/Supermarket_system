import pandas as pd
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from ..db.models.product import Product
from ..db.models.customer import Customer
from ..db.models.purchase import Purchase


async def seed_database(session: AsyncSession):
    result = await session.execute(select(Product).limit(1))
    if result.first():
        return

    products_df = pd.read_csv(f"data/products_list.csv")
    product_map = {}
    for _, row in products_df.iterrows():
        prod = Product(name=row['product_name'], price=row['unit_price'])
        session.add(prod)
        product_map[row['product_name']] = prod

    await session.flush()

    purchases_df = pd.read_csv('data/purchases.csv')

    unique_user_ids = purchases_df['user_id'].unique()
    for u_id in unique_user_ids:
        session.add(Customer(id=str(u_id)))

    await session.flush()

    for _, row in purchases_df.iterrows():
        new_purchase = Purchase(
            supermarket_id=row['supermarket_id'],  #
            customer_id=str(row['user_id']),
            timestamp=pd.to_datetime(row['timestamp']).tz_localize('UTC'),
            total_amount=row['total_amount']
        )

        items_names = row['items_list'].split(',')
        for name in items_names:
            if name in product_map:
                new_purchase.items.append(product_map[name])

        session.add(new_purchase)

    await session.commit()