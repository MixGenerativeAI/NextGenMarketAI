import os

from dotenv import load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

load_dotenv(".env", override=False)


class EnvConfig(BaseSettings):
    """Application environment configuration."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )


class DevConfig(EnvConfig):
    database_url: str = Field(..., alias="DATABASE_URL")


class TestConfig(EnvConfig):
    database_url: str = Field(..., alias="TEST_DATABASE_URL")


def get_env() -> EnvConfig:
    """
    Returns the application environment configuration.

    The configuration is based on the environment variable APP_ENV, which can be either "test" or "development".
    If APP_ENV is not set, the default is "development".

    Returns:
        EnvConfig: The application environment configuration.
    """
    app_env = os.environ.get("APP_ENV", "development")
    if app_env == "test":
        return TestConfig()
    return DevConfig()
