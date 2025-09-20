from typing import Any, Dict, Union, get_args, get_origin

from fastapi import HTTPException
from pydantic import BaseModel


class BaseValidator:
    def __init__(self, field_name: str, value: Any, optional: bool = False) -> None:
        self.field_name = field_name
        self.value = value
        self.optional = optional

    def validate_required(self) -> Any:
        if not self.optional and self.value is None:
            raise HTTPException(
                status_code=400, detail=f"{self.field_name} is required"
            )
        return self.value

    def validate_no_injection(self) -> Any:
        dangerous_patterns = [";", "--", "/*", "*/", "DROP", "<script>", "../"]
        if self.value and any(
            pattern.lower() in str(self.value).lower() for pattern in dangerous_patterns
        ):
            raise HTTPException(
                status_code=400, detail=f"Invalid characters in {self.field_name}"
            )
        return self.value

    @classmethod
    def validate(cls, data: BaseModel):
        provided_fields = data.model_dump(exclude_unset=True)
        for field_name, value in provided_fields.items():
            field_type = data.__annotations__.get(field_name)
            optional = False
            if get_origin(field_type) is Union and type(None) in get_args(field_type):
                optional = True
            validator = cls(field_name, value, optional=optional)
            validator.validate_no_injection()
            validator.validate_required()
        return data
