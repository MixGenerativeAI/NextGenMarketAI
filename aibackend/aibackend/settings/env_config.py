import os

from dotenv import load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

load_dotenv(".env")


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
    app_env = os.getenv("APP_ENV")
    if (
        app_env != "development"
    ):  # in future we have to configure for different env and different db urls according to env
        return DevConfig()
    return TestConfig()


env = get_env()
