from fastapi import FastAPI, APIRouter
import os

base_router = APIRouter(
    prefix="/api/v1",
    tags=["api_v1"]
)

@base_router.get("/")
async def welcome():
    app_name = os.getenv('APP_NAME')
    return{
        "message": f"Hello ALL! Welcome to {app_name}"
    }