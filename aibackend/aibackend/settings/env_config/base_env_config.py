"""This module contains the base environment configuration for the application."""
from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict
import os
from dotenv import load_dotenv
#Loading environment variable from a .env file
#accessing the variable here
DB_ENGINE=os.getenv("DB_ENGINE")
DB_DATABASE=os.getenv("DB_DATABASE")
DB_HOST=os.getenv("DB_HOST")
DB_PASSWORD=os.getenv("DB_PASSWORD")
DB_PORT=os.getenv("DB_PORT")
DB_USER=os.getenv("DB_USER")

load_dotenv(".env", override=False)


class BaseEnvConfig(BaseSettings):
    """Application environment configuration."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )
