from aibackend.common.views.validators import BaseValidator

from ..input_data_type import RevenueInputType


class RevenueValidator(BaseValidator):
    @classmethod
    def validate(cls, data: RevenueInputType):
        super().validate(data)
        return data
