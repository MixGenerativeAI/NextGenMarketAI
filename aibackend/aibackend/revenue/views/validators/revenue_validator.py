from typing import TYPE_CHECKING

from fastapi import HTTPException

from aibackend.common.views.validators import BaseValidator

if TYPE_CHECKING:
    from ..input_data_type import RevenueInputType


class RevenueValidator(BaseValidator):
    @classmethod
    def validate(cls, data: "RevenueInputType"):
        super().validate(data)
        if not data.city:
            raise HTTPException(status_code=400, detail="City is required")
        return data
