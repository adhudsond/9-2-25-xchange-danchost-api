import os, pytest

@pytest.fixture(scope="session", autouse=True)
def anyio_backend():
    yield "asyncio"

@pytest.fixture(scope="session", autouse=True)

async def prepare_database():
    os.environ["APP_ENV"] = "test"
    from app.db import db_handler
    from app.models import BaseORMModel

    async with db_handler.get_async_connection() as conn:
        await conn.run_sync(BaseORMModel.metadata.create_all)
    yield
    async with db_handler.get_async_connection() as conn:
        await conn.run_sync(BaseORMModel.metadata.drop_all)


@pytest.fixture(scope="session", autouse=True)
async def async_client():
    from httpx import AsyncClient

    from app.factory import create_app

    async with AsyncClient(app=create_app(), base_url="http://test") as client:
        yield client
