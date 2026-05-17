from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlmodel import SQLModel

from src.app.Core.config import settings

DATABASE_URL= str(settings.ASYNC_DB_URI)
POOL_SIZE= settings.POOL_SIZE

async_engine= create_async_engine(
    url= DATABASE_URL,
    echo= True,
    pool_size= POOL_SIZE,
    max_overflow= 20,
    pool_timeout= 30,
    pool_recycle= 1800,
    pool_pre_ping= True,
    future= True
)

async_session_factory= sessionmaker(
    bind= async_engine,
    class_= AsyncSession,
    expire_on_commit= False,
    autoflush= False,
    future= True
)

async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_factory() as session:
        try:
            yield session
        finally:
            await session.close()

async def init_db() -> None:
    async with async_engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)
