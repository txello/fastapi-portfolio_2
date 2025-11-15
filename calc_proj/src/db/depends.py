from typing import Any, AsyncGenerator
from sqlmodel.ext.asyncio.session import AsyncSession

from .session import Session


async def get_session() -> AsyncGenerator[AsyncSession, Any]:
    """Получить асинхронную сессию для работы с базой данных.

    Yield:
        AsyncSession: Асинхронная сессия для работы с базой данных.
    """
    try:
        async_session = Session
        async with async_session() as session:
            yield session
    finally:
        await session.close()
