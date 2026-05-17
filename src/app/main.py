from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.app.Core.db import get_session, init_db
from src.app.Core.config import settings
from src.app.Models.models import P_table, USER
from src.app.API.v1.api import api_router

@asynccontextmanager
async def server(app:FastAPI):
    print("SERVER STARTING")
    print(settings.ASYNC_DB_URI)
    print(settings.REDIS_URL)
    await init_db()
    get_session()
    yield
    print("SERVER_CLOSING")

app= FastAPI(
    lifespan= server
)

app.include_router(api_router, prefix="/v1")
