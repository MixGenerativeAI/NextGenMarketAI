"""This module contains the development environment configuration for the application."""
from pydantic import Field

from .base_env_config import BaseEnvConfig


class DevConfig(BaseEnvConfig):
    """Development environment configuration."""

    database_url: str = Field(..., alias="DATABASE_URL")
