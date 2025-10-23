"""This module resolves and provides the correct environment configuration."""
import os

from .base_env_config import BaseEnvConfig
from .dev_config import DevConfig
from .test_config import TestConfig


class EnvResolver:
    """Resolves and provides the correct environment configuration."""

    _default_env: str = "development"
    _env_map: dict[str, [BaseEnvConfig]] = {
        "test": TestConfig,
        "development": DevConfig,
    }

    @classmethod
    def get_config(cls) -> "BaseEnvConfig":
        """
        Retrieve the appropriate environment configuration instance.

        Reads APP_ENV (defaults to "development") and returns
        the matching configuration class.

        Returns:
            BaseEnvConfig: The application environment configuration.
        """
        app_env = os.environ.get("APP_ENV", cls._default_env).lower()
        config_class = cls._env_map.get(app_env, DevConfig)
        return config_class()
