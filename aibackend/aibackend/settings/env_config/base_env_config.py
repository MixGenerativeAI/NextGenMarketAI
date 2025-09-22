"""This module contains the base environment configuration for the application."""
from dotenv import load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

load_dotenv(".env", override=False)


class BaseEnvConfig(BaseSettings):
    """Application environment configuration."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    # API Version Configuration
    api_version: str = Field(default="v0.1.0-beta", alias="API_VERSION")
