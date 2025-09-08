import pytest
from settings.database import DatabaseInitializer
from settings.session_managers import DBSessionContext
from sqlalchemy_utils import create_database, database_exists, drop_database
from tortoise import Tortoise

from aibackend.settings.env_config import env


@pytest.fixture(scope="session", autouse=True)
async def setup_test_database():
    test_url_sqlalchemy = env.test_database_url.replace(
        "postgres://", "postgresql+psycopg2://"
    )

    if database_exists(test_url_sqlalchemy):
        drop_database(test_url_sqlalchemy)
    create_database(test_url_sqlalchemy)

    initializer = DatabaseInitializer()  # now picks up test DB
    await Tortoise.init(config=initializer.generate_tortoise_orm_dict())
    await Tortoise.generate_schemas()

    yield DBSessionContext()

    await Tortoise.close_connections()
