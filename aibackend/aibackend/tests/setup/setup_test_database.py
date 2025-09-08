"""Setup and teardown of a test database for the test suite."""
import os

import pytest
from alembic import command
from alembic.config import Config
from settings.database.database_session_manager import DatabaseSessionManager
from sqlalchemy_utils import create_database, database_exists, drop_database

TEST_DB_URL = "postgresql+psycopg2://postgres:root@localhost:5432/test_db"


@pytest.fixture(scope="session", autouse=True)
def setup_test_database():
    """
    Set up a test database that is torn down after all tests run.

    This fixture creates a test database at the URL specified in TEST_DB_URL,
    applies all migrations to it, and then tears it down after all tests have
    run. The database session is yielded to the tests.

    NOTE: This fixture is marked as autouse=True, so it will be run automatically
    before all tests, and its result will be available to all tests without
    needing to be explicitly passed in as an argument.
    """
    os.environ["DATABASE_URL"] = TEST_DB_URL

    if database_exists(TEST_DB_URL):
        drop_database(TEST_DB_URL)
    create_database(TEST_DB_URL)

    # Change to the correct directory for alembic operations
    original_cwd = os.getcwd()
    alembic_dir = os.path.join(os.path.dirname(__file__), "../..")
    os.chdir(alembic_dir)
    
    try:
        alembic_cfg = Config("alembic.ini")
        alembic_cfg.set_main_option("sqlalchemy.url", TEST_DB_URL)
        command.upgrade(alembic_cfg, "head")
    finally:
        os.chdir(original_cwd)
    database_session = DatabaseSessionManager()

    yield database_session

    drop_database(TEST_DB_URL)
