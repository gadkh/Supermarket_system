from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers.health import router as alive_route
from app.routers.purchase import router as purchase_route
from app.routers.manager import router as manager_route
from app.routers.auth import router as auth_route
from app.db.session import engine, Base, AsyncSessionLocal
from app.db.seed import seed_database
from app.core.logger import setup_logging
import logging
from contextlib import asynccontextmanager


import asyncio

@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_logging()
    logger = logging.getLogger("iCash.main")

    max_retries = 5
    for attempt in range(1, max_retries + 1):
        try:
            logger.info(f"Connecting to database (attempt {attempt}/{max_retries})...")
            async with engine.begin() as conn:
                await conn.run_sync(Base.metadata.create_all)
            logger.info("Tables created successfully!")

            async with AsyncSessionLocal() as session:
                await seed_database(session)
            logger.info("Seed process completed successfully.")
            break
        except Exception as e:
            if attempt < max_retries:
                wait_time = 2 ** attempt
                logger.warning(f"Database not ready: {e}. Retrying in {wait_time}s...")
                await asyncio.sleep(wait_time)
            else:
                logger.error(f"Failed to connect to database after {max_retries} attempts: {e}")
                raise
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
