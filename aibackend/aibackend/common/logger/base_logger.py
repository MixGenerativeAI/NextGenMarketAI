"""This module proides a base logger class for logging functionality in the application."""

import inspect
import logging
from typing import Optional

import structlog

from ..enums import LogFunctionStateEnum, LoggingLevelEnum


class BaseLogger(logging.Handler):
    """Base class for logging functionality in the application."""

    def __init__(self, instance: "object") -> None:
        """Initialize the logger with the instance's class name and module.

        Args:
            instance (object): The instance of the class that will use this logger.

        Returns:
            None
        """
        super().__init__()
        self.instance = instance
        self.enable_sql_logging = True  # TODO: Add this to ENV file
        self.class_name = self.instance.__class__.__name__
        self.logger = structlog.get_logger(self.instance.__module__)
        self.state_messages = {
            LogFunctionStateEnum.ENTRY: "Execution started",
            LogFunctionStateEnum.EXIT: "Executed",
            LogFunctionStateEnum.IN_PROCESSING: "Processing",
            LogFunctionStateEnum.ERROR: "Error in",
        }
        self.tortoise_logger = logging.getLogger("tortoise")
        self.tortoise_logger.setLevel(logging.DEBUG)
        self.tortoise_logger.addHandler(self)
        self._log_initialization()

    def emit(self, record: logging.LogRecord) -> None:
        """
        Handle a logging record emitted by a logger.

        This method is called by a logger when a record is emitted. It formats the record into a log message
        and logs it at the specified logging level. If SQL logging is enabled, it also logs the SQL query
        with the required parameters.

        :param record: The logging.LogRecord instance to log.
        """
        if self.enable_sql_logging:
            log_msg = self.format(record)
            self.log_function(
                log_text="SQL query",
                logger_type=LoggingLevelEnum.DEBUG,
                state=LogFunctionStateEnum.IN_PROCESSING,
                arguments={"query": log_msg},
            )

    def _log_initialization(self) -> None:
        """Log the initialization of the logger with class and file name."""
        file_name = self.instance.__module__.split(".")[-1]
        self._log("info", f"__Initialized class__: {self.class_name}: {file_name}.")

    def log_function(
        self,
        log_text: Optional[str] = None,
        logger_type: "LoggingLevelEnum" = LoggingLevelEnum.INFO,
        arguments: Optional[dict] = None,
        state: Optional["LogFunctionStateEnum"] = None,
    ) -> None:
        """
        Log a message indicating the state of function execution.

        Logs a message that includes the name of the calling function, a custom log text (if provided),
        function state (entry, exit, in_processing, or error), and any additional arguments. The logged
        message is categorized by the specified logging level.

        :param
            log_text: Optional custom log message to append to the log.
                Defaults to None.
            logger_type: The logging level to use for logging the message.
                Defaults to `LoggingLevelEnum.INFO`.
            arguments: Optional dictionary of additional context or arguments to log.
                Defaults to None.
        :param
            state: Indicates the state of function execution using LogFunctionStateEnum.
                Defaults to LogFunctionStateEnum.ENTRY if not provided.
        :return:
            None, as the function performs logging without returning any value.
        """
        function_name = inspect.currentframe().f_back.f_code.co_name
        state_message = self.state_messages.get(
            state, "Executing"
        )  # fallback to "Executing"
        message = f"__{state_message} function__: {function_name}"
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
