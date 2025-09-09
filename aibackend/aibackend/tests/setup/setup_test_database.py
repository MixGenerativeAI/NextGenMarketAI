import os
from importlib import reload

import pytest_asyncio
from settings.database import DatabaseInitializer
from sqlalchemy_utils import create_database, database_exists, drop_database
from tortoise import Tortoise

from aibackend.settings.env_config import get_env

env = get_env()


@pytest_asyncio.fixture(scope="session", autouse=True)
async def setup_test_database():
    os.environ["APP_ENV"] = "test"
    env = get_env()

    test_url_sqlalchemy = env.database_url.replace(
        "postgres://", "postgresql+psycopg2://"
    )

    if database_exists(test_url_sqlalchemy):
        drop_database(test_url_sqlalchemy)
    create_database(test_url_sqlalchemy)

    orm_dict = DatabaseInitializer().generate_tortoise_orm_dict()
    await Tortoise.init(config=orm_dict)
    await Tortoise.generate_schemas()
    yield
    await Tortoise.close_connections()
    drop_database(test_url_sqlalchemy)
