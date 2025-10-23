"""This module provides the `BaseValidator` class for input data validation."""
from typing import Any, Union, get_args, get_origin

from fastapi import HTTPException
from pydantic import BaseModel


class BaseValidator:
    """Base validator class for input data validation."""

    DANGEROUS_PATTERNS = [";", "--", "/*", "*/", "DROP", "<script>", "../"]

    def __init__(self, field_name: str, value: Any) -> None:
        """
        Initialize the BaseValidator instance.

        Args:
            field_name (str): The name of the field being validated.
            value (Any): The value of the field being validated.
        """
        self.field_name = field_name
        self.value = value
        self.field_type = None

    @classmethod
    def validate(cls, data: BaseModel) -> BaseModel:
        """
        Validate input data against specified rules.

        This method takes a pydantic BaseModel as input and validates each field against specified rules.
        It checks for the presence of dangerous patterns and ensures required fields are present.

        Args:
            data (BaseModel): The input data to be validated.

        Returns:
            BaseModel: The validated input data.

        Raises:
            HTTPException: If the input data contains dangerous patterns or is missing required fields.
        """
        provided_fields = data.model_dump(exclude_unset=True)
        for field_name, value in provided_fields.items():
            validator = cls(field_name, value)
            validator.validate_no_injection()
            validator.validate_required()
        return data

    @staticmethod
    def _is_optional(field_type: Any) -> bool:
        return get_origin(field_type) is Union and type(None) in get_args(field_type)

    def validate_required(self) -> Any:
        """
        Validate a field to ensure it is not None.

        This method checks if the input value for a field is None.
        If so, it raises an HTTPException with a status code of 400 and a
        detail message indicating that the field is required.

        :return:
            Any: The validated input value.
        :raises
            HTTPException: If the input value is None.
        """
        if not self._is_optional(self.field_type) and self.value is None:
            raise HTTPException(
                status_code=400, detail=f"{self.field_name} is required"
            )
        return self.value

    def validate_no_injection(self) -> Any:
        """
        Validate a field to ensure it does not contain any dangerous patterns.

        This method checks if the input value for a field contains any of the predefined dangerous patterns.
        If so, it raises an HTTPException with a status code of 400 and a detail message indicating that the field contains invalid characters.

        :return:
            Any: The validated input value.
        :raises
            HTTPException: If the input value contains any of the predefined dangerous patterns.
        """
        if self.value and any(
            pattern.lower() in str(self.value).lower()
            for pattern in self.DANGEROUS_PATTERNS
        ):
            raise HTTPException(
                status_code=400, detail=f"Invalid characters in {self.field_name}"
            )
        return self.value
