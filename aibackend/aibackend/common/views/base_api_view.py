from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from .validators import BaseValidator


class BaseApiView(ABC):
    input_class = None
    validator_class: "BaseValidator" = None
    permission_classes: List = []
    description: List[str]

    def run_validation(self, input_data):
        if self.validator_class:
            return self.validator_class.validate(input_data)
        raise Exception("Validator class not defined.")

    @abstractmethod
    def process_view(self):
        raise NotImplementedError
