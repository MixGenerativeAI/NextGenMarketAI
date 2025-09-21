"""This module contains the base class for all resolvers."""
from abc import ABC, abstractmethod
from typing import Any

from aibackend.common.enums import LogFunctionStateEnum, LoggingLevelEnum
from aibackend.common.logger import BaseLogger
from aibackend.common.response_data_type import BaseResponseType


class BaseResolver(ABC):
    """This is the base class for all resolvers."""

    def __init__(self) -> None:
        """
        Initialize the BaseResolver object.

        This method initializes the logger with the BaseResolver object as the instance.
        """
        self.logger = BaseLogger(instance=self)

    @abstractmethod
    async def resolve(self, *args: Any, **kwargs: Any) -> Any:
        """
        Resolve the input data according to the resolver's logic.

        This method is an abstract method that must be overridden by subclasses. It takes the input data as a parameter
        and resolves it according to the resolver's logic, returning the resolved data.

        :raises NotImplementedError: If not overridden by the subclass.
        """
        raise NotImplementedError("Child resolver must implement 'resolve' method")

    async def execute(self, *args: Any, **kwargs: Any) -> BaseResponseType:
        """
        Execute the resolver's logic and return the result.

        This method wraps the 'resolve' method with logging and error handling. It logs the entry and exit of the method,
        as well as any errors that occur during execution. If an error occurs, it returns a BaseResponseType instance
        with a success status of False and the error message.

        :param args: Positional arguments to pass to the resolver's 'resolve' method.
        :param kwargs: Keyword arguments to pass to the resolver's 'resolve' method.
        :return: A BaseResponseType containing the result of the resolver's logic.
        """
        try:
            self.logger.log_function(
                log_text=f"Processing {self.__class__.__name__}",
                logger_type=LoggingLevelEnum.INFO,
                state=LogFunctionStateEnum.ENTRY,
                arguments={"input": args, "kwargs": kwargs},
            )
            result = await self.resolve(*args, **kwargs)
            self.logger.log_function(
                log_text=f"Processed {self.__class__.__name__}",
                logger_type=LoggingLevelEnum.INFO,
                state=LogFunctionStateEnum.EXIT,
            )
            return result
        except Exception as e:
            self.logger.log_function(
                log_text=f"Error in processing {self.__class__.__name__}",
                logger_type=LoggingLevelEnum.ERROR,
                state=LogFunctionStateEnum.ERROR,
                arguments={"error": str(e)},
            )
            return BaseResponseType(success=False, errors=str(e))
