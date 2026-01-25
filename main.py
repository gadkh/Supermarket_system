from fastapi import FastAPI
from iCash.app.routers.health import router as alive_route
from contextlib import asynccontextmanager
from iCash.app.db.session import engine
from iCash.app.db.session import Base


app =  FastAPI()

app.include_router(alive_route)

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Connecting to engine to create tables...")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("Tables created successfully!")
    yield

app = FastAPI(title="Supermarket_system",
              lifespan=lifespan)


@app.get("/")
async def root():
    return {"message": "Hello World"}



if __name__ == '__main__':
    pass
