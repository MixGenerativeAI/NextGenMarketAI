"""This module provides a registry for managing table name prefixes for different applications."""
from typing import Dict


class ModelPrefixRegistry:
    """Registry for managing table name prefixes for different applications."""

    _prefixes: Dict[str, str] = {}

    @classmethod
    def register(cls, app_name: str, prefix: str) -> None:
        """
        Register an application name with a table name prefix.

        This method registers the given application name with a custom table name prefix. The prefix will be used
        to construct the table name for all models defined under the application by prepending it to the model name.

        Args:
            app_name: The application name to register. This is typically the module path of the application, e.g.
                "administrator.models".
            prefix: The table name prefix for the application.
        """
        cls._prefixes[app_name] = prefix

    @classmethod
    def get_tablename(cls, app_name: str, model_name: str) -> str:
        """
        Construct the table name from the given application name and model name.

        This method takes an application name and a model name and returns the fully qualified table name.
        If the application name is registered with a table name prefix, the prefix is used instead of the application name.
        The table name is constructed by prepending the prefix and appending the model name in lowercase.

        Args:
            app_name: The application name to use for constructing the table name.
            model_name: The model name to use for constructing the table name.

        Returns:
            The fully qualified table name as a string.
        """
        prefix = cls._prefixes.get(app_name, app_name)
        return f"{prefix}_{model_name.lower()}"

    @classmethod
    def resolve(cls, module_name: str, model_name: str) -> str:
        """
        Resolve a model name to its fully qualified table name.

        This method takes a module name and a model name and returns the fully qualified table name.
        The table name is constructed by taking the application name from the module name, and prepending it
        to the model name in lowercase. If the application name is registered with a table name prefix,
        the prefix is used instead of the application name.

        Args:
            module_name: The module name of the model, e.g. "administrator.models.app_user".
            model_name: The name of the model, e.g. "AppUser".

        Returns:
            The fully qualified table name as a string.
        """
        parts = module_name.split(".")

        if "models" in parts:
            app_index = parts.index("models") - 1
            app_name = parts[app_index]
        else:
            app_name = parts[-2]
        return cls.get_tablename(app_name, model_name)
