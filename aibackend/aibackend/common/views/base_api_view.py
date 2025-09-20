from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, Dict, List

if TYPE_CHECKING:
    from .validators import BaseValidator


class BaseApiView(ABC):
    input_class = None
    validator_class: "BaseValidator" = None
    permission_classes: List = []
    description: List[str]
    input_data: Dict[str, str] = {}

    def __init__(self, input_data=None):
        """
        Base constructor to run validation on input_data
        """
        if input_data is not None:
            self.input_data = self.run_validation(input_data)
        else:
            self.input_data = None

    def run_validation(self, input_data):
        if self.validator_class:
            return self.validator_class.validate(input_data)
        raise Exception("Validator class not defined.")

    @abstractmethod
    def process_view(self):
        raise NotImplementedError
