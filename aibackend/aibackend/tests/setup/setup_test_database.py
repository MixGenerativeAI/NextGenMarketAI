"""Pytest fixtures for setting up and tearing down a test database."""
import pytest
from tests.setup.test_database_helper import manage_db

from aibackend.settings.database import DatabaseInitializer


@pytest.fixture(scope="session")
def anyio_backend():
    """
    Pytest fixture that specifies the anyio backend to use.

    This fixture is used to tell pytest which anyio backend to use when running tests. In this case, we are using
    the "asyncio" backend which is the default anyio backend. This fixture is marked as `scope="session"` which means
    that it will only be run once for the entire test session.
    """
    return "asyncio"


@pytest.fixture(scope="session", autouse=True)
async def db_session():
    """
    Pytest fixture that creates a test database before running all tests and removes it after all tests have finished.

    This fixture creates a test database before running all tests. It also ensures that the database is properly cleaned up
    after all tests have finished. This fixture is marked as `autouse=True` which means that pytest will automatically
    run this fixture for all tests in this package without needing to explicitly reference it in the test.

    The fixture is also marked as `scope="session"` which means that it will only be run once for the entire test session.
    This is important because creating a database is an expensive operation that shouldn't be repeated for each test.
    """
    test_db_name = "test_db"
    test_db_url = f"postgres://postgres:root@localhost:5432/{test_db_name}"

    await manage_db(f"DROP DATABASE IF EXISTS {test_db_name} WITH (FORCE)")
    await manage_db(f"CREATE DATABASE {test_db_name}")

    db_initializer = DatabaseInitializer(db_url=test_db_url)
    db_initializer.generate_tortoise_orm_dict()
    await db_initializer.init()
    yield
    await db_initializer.close()
    await manage_db(f"DROP DATABASE {test_db_name} WITH (FORCE)")
