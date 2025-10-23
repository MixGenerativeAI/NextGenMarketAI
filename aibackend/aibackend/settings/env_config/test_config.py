"""This module contains the test environment configuration for the application."""
from pydantic import Field

from .base_env_config import BaseEnvConfig


class TestConfig(BaseEnvConfig):
    """Test environment configuration."""

    database_url: str = Field(..., alias="TEST_DATABASE_URL")
