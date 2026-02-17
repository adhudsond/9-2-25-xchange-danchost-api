from contextlib import asynccontextmanager, contextmanager

from pydantic_settings import BaseSettings
from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import SQLAlchemyError
from .exceptions import ORMError

from .utils.env import load_env


class DBHandler:
    class DBSettings(BaseSettings):
        model_config = {"env_prefix": "DB_", "case_sensitive": False}
        user: str
        password: str
        host: str
        port: str
        name: str

        def __init__(self, *args, **kwargs):
            load_env()
            super().__init__(*args, **kwargs)

    def __init__(self) -> None:
        settings = self.DBSettings()
        self._engine = create_async_engine((
            f"postgresql+asyncpg://{settings.user}:{settings.password}@"
            f"{settings.host}:{settings.port}/{settings.name}"
        ), future=True)

        self._sync_engine = create_engine((
            f"postgresql+psycopg2://{settings.user}:{settings.password}@"
            f"{settings.host}:{settings.port}/{settings.name}"
        ))
        self._async_sessionmaker = async_sessionmaker(self._engine)
        self._sync_sessionmaker = sessionmaker(self._sync_engine)

    @contextmanager
    def get_sync_connection(self):
        try:
            with self._sync_engine.begin() as conn:
                yield conn
            conn.close()
        except SQLAlchemyError as e:
            raise ORMError(str(e))

    @asynccontextmanager
    async def get_async_connection(self):
        async with self._engine.begin() as conn:
            yield conn
        await conn.close()

    @asynccontextmanager
    async def get_async_session(self):
        async with self._async_sessionmaker() as session:
            yield session
        await session.close()


db_handler = DBHandler()
