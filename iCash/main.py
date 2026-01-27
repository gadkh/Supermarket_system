from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers.health import router as alive_route
from app.routers.purchase import router as purchase_route
from app.routers.manager import router as manager_route
from app.routers.auth import router as auth_route
from app.db.session import engine, Base, AsyncSessionLocal
from app.db.seed import seed_database
from contextlib import asynccontextmanager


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

# CORS configuration for iCash-UI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_route)
app.include_router(alive_route)
app.include_router(purchase_route)
app.include_router(manager_route)


@app.get("/")
async def root():
    return {"message": "Hello World"}



if __name__ == '__main__':
    pass
