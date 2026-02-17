import asyncio
import os

os.environ["APP_ENV"] = "prod"

import sys
from logging.config import fileConfig

from sqlalchemy import Connection

from alembic import context


config = context.config
fileConfig(config.config_file_name)  # type:ignore

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app.db import db_handler
from app.models import BaseORMModel


def run_migrations_offline():
    with db_handler.get_sync_connection() as conn:
        context.configure(connection=conn, target_metadata=BaseORMModel.metadata)
        with context.begin_transaction():
            context.run_migrations()


async def run_async_migrations():
    def do_run_migrations(connection: Connection):
        context.configure(connection=connection, target_metadata=BaseORMModel.metadata)
        with context.begin_transaction():
            context.run_migrations()

    async with db_handler.get_async_connection() as conn:
        await conn.run_sync(do_run_migrations)


if context.is_offline_mode():
    run_migrations_offline()
else:
    asyncio.run(run_async_migrations())
