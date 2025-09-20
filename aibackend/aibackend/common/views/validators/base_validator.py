from typing import Any, Dict

from fastapi import HTTPException


class BaseValidator:
    def __init__(self, field_name: str, value: Any) -> None:
        self.field_name = field_name
        self.value = value

    def validate_required(self) -> Any:
        if self.value is None or (
            isinstance(self.value, str) and not self.value.strip()
        ):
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
    def validate(cls, data: Dict[str, Any]) -> Dict[str, Any]:
        for field_name, value in data.__dict__.items():
            validator = cls(field_name, value)
            validator.validate_no_injection()
            validator.validate_required()
        return data
