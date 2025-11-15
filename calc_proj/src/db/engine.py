from sqlalchemy.ext.asyncio import create_async_engine

from config import db_url


Engine = create_async_engine(
    db_url,
    echo=True,
    future=True,
)
