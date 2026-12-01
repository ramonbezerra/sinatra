from fastapi import FastAPI
from app.api.v1 import user

app = FastAPI()

app.include_router(user.router)

@app.get("/")
async def read_root():
    return {"message": "Hello, World!"}