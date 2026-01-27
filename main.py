from fastapi import FastAPI
from iCash.app.routers.health import router as alive_route
from iCash.app.routers.purchase import router as purchase_route
from iCash.app.routers.manager import router as manager_route
from iCash.app.routers.auth import router as auth_route
from contextlib import asynccontextmanager
from iCash.app.db.session import engine, Base, AsyncSessionLocal
from iCash.app.db.seed import seed_database


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Connecting to engine to create tables...")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("Tables created successfully!")

    async with AsyncSessionLocal() as session:
        await seed_database(session)
    print("Seed process completed successfully.")
    yield

app = FastAPI(title="Supermarket_system",
              lifespan=lifespan)

app.include_router(auth_route)
app.include_router(alive_route)
app.include_router(purchase_route)
app.include_router(manager_route)


@app.get("/")
async def root():
    return {"message": "Hello World"}



if __name__ == '__main__':
    pass
