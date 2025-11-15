from sqlalchemy.ext.asyncio import async_sessionmaker
from sqlmodel.ext.asyncio.session import AsyncSession

from .engine import Engine

Session = async_sessionmaker(
    Engine,
    class_=AsyncSession,
    expire_on_commit=False
)
