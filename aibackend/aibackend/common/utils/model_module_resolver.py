"""This module define ModelModuleResolver."""
import pkgutil
from importlib import import_module
from typing import List


class ModelModuleResolver:
    """
    Resolve Tortoise model module paths for a given app label.

    Pass an app label like "user" or "business". This will:
    - Import `<app>.models`
    - If it's a package, discover and include all submodules (e.g. `user.models.profile`)
    - Always include the root `"<app>.models"` itself
    - Optionally include `aerich.models`
    """

    @staticmethod
    def modules_for_app(app_label: str, include_aerich: bool = True) -> List[str]:
        """
        Discover model modules for an app.

        Args:
            app_label: e.g. "user" or "business"
            include_aerich: append "aerich.models" (default True)

        Returns:
            List[str]: module import paths suitable for Tortoise config.
        """
        root = f"{app_label}.models"
        modules: List[str] = [root]

        try:
            mod = import_module(root)
        except ModuleNotFoundError as exc:
            raise ModuleNotFoundError(
                f"Could not import '{root}'. Ensure the app has a models module/package."
            ) from exc

        # If models is a package (directory), walk submodules
        if hasattr(mod, "__path__"):  # models/ package
            prefix = mod.__name__ + "."
            for _, name, is_pkg in pkgutil.walk_packages(mod.__path__, prefix):
                if not is_pkg:  # only include concrete modules, not packages
                    modules.append(name)

        if include_aerich and "aerich.models" not in modules:
            modules.append("aerich.models")

        return modules
