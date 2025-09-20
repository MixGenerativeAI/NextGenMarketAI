"""This module proides a base logger class for logging functionality in the application."""
import inspect
from typing import Optional

import structlog

from ..enums import LoggingLevelEnum


class BaseLogger:
    """Base class for logging functionality in the application."""

    def __init__(self, instance: "object") -> None:
        """Initialize the logger with the instance's class name and module.

        Args:
            instance (object): The instance of the class that will use this logger.

        Returns:
            None
        """
        self.instance = instance
        self.class_name = self.instance.__class__.__name__
        self.logger = structlog.get_logger(self.instance.__module__)
        self._log_initialization()

    def _log_initialization(self) -> None:
        """Log the initialization of the logger with class and file name."""
        file_name = self.instance.__module__.split(".")[-1]
        self._log("info", f"__Initialized class__: {self.class_name}: {file_name}.")

    def log_function(
        self,
        log_text: Optional[str] = None,
        logger_type: "LoggingLevelEnum" = LoggingLevelEnum.INFO,
        arguments: Optional[dict] = None,
        is_entry: bool = True,
    ) -> None:
        """
        Log a message indicating the state of function execution.

        Logs a message that includes the name of the calling function, a custom log text (if provided),
        function state (executing or executed), and any additional arguments. The logged message is
        categorized by the specified logging level.

        :param
            log_text: Optional custom log message to append to the log.
                Defaults to None.
            logger_type: The logging level to use for logging the message.
                Defaults to `LoggingLevelEnum.INFO`.
            arguments: Optional dictionary of additional context or arguments to log.
                Defaults to None.
        :param
            is_entry: Indicates whether the log is for function start (True) or
                function completion (False). Defaults to True.
        :return:
            None, as the function performs logging without returning any value.
        """
        function_name = inspect.currentframe().f_back.f_code.co_name
        state = "Executing" if is_entry else "Executed"
        message = f"__{state} function__: {function_name}"
        if log_text:
            message += f" : {log_text}."
        return self._log(logger_type.value.lower(), message, arguments)

    def _log(self, level: str, message: str, arguments: Optional[dict] = None) -> None:
        """Log a message at the specified logging level.

        Args:
            level (str): The logging level (e.g., 'info', 'debug', 'error').
            message (str): The message to log.
            arguments (Optional[dict]): Additional arguments to pass to the logger.

        Returns:
            The result of the logging operation.
        """
        log_method = getattr(self.logger, level, self.logger.info)
        return log_method(message, **(arguments or {}))
