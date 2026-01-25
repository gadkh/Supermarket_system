from fastapi import FastAPI
from iCash.app.routers.health import router as alive_route

app =  FastAPI()

app.include_router(alive_route)

@app.get("/")
async def root():
    return {"message": "Hello World"}



if __name__ == '__main__':
    pass
