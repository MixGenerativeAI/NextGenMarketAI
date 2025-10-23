"""Initialize the `CommonServices`."""
from .category_service import CategoryService
from .subcategory_service import SubcategoryService


class CommonServices:
    """This class contains common services."""

    def __init__(self) -> None:
        """Initialize the `CommonServices`."""
        self.category_service = CategoryService()
        self.subcategory_service = SubcategoryService()
