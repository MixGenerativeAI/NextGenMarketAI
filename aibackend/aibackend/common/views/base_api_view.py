"""This module defines the BaseApiView class for creating API views."""
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, Any, Dict, List

from ..enums import LoggingLevelEnum
from ..logger import BaseLogger

if TYPE_CHECKING:
    from pydantic import BaseModel

    from .validators import BaseValidator


class BaseApiView(ABC):
    """This is the base class for creating API views."""

    input_class = None
    validator_class: "BaseValidator" = None
    permission_classes: List = []
    description: List[str]
    input_data: Dict = None

    def __init__(self, input_data: Dict = None) -> None:
        """
        Initialize the BaseApiView object.

        :param input_data: Input data to be processed by the view.
        """
        self.input_data = input_data
        self.logger = BaseLogger(instance=self)

    @classmethod
    def from_input(cls, input_data: Dict[str, Any]) -> "BaseApiView":
        """
        Initialize a BaseApiView object from input data.

        This method takes input data and returns a BaseApiView object. It first checks if the validator class
        is defined. If not, it raises an Exception. Then, it validates the input data using the validator class
        and returns a BaseApiView object with the validated data.

        :param input_data: Input data to be processed by the view.
        :return: A BaseApiView object with the validated input data.
        :raises Exception: If the validator class is not defined.
        """
        if not cls.validator_class:
            raise Exception("Validator class not defined.")
        return cls(cls.validator_class.validate(input_data))

    def run_validation(self, input_data: "BaseModel") -> "BaseModel":
        """
        Validate input data against specified rules.

        This method takes input data and a validator class as parameters. If the validator class is defined, it
        validates the input data using the validator class and returns the validated data. If not, it
        raises an Exception.

        :param input_data: Input data to be validated.
        :return: The validated input data.
        :raises Exception: If the validator class is not defined.
        """
        if self.validator_class:
            return self.validator_class.validate(input_data)
        raise Exception("Validator class not defined.")

    def process_request(self) -> None:
        """
        Process the input request.

        This method logs the input request using the logger and then calls the process_view method to process the input data.

        :param self: The BaseApiView object.
        :return: None
        """
        self.logger.log_function(
            log_text=f"{self.__class__.__name__.upper()}_REQUEST Received",
            logger_type=LoggingLevelEnum.INFO,
            is_entry=True,
            arguments={"input_data": self.input_data},
        )
        return self.process_view()

    @abstractmethod
    def process_view(self) -> NotImplementedError:
        """
        Process input data according to the view's logic.

        This method must be overridden by subclasses. It takes the validated input data as a parameter and
        processes it according to the view's logic, returning the processed data.

        :return: The processed input data.
        :raises NotImplementedError: If not overridden by the subclass.
        """
        raise NotImplementedError
