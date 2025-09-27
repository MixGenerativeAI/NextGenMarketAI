"""This module contains the SQLLogHandler class for redirecting tortoise SQL logs into BaseLogger."""
import logging

from ..enums import LogFunctionStateEnum, LoggingLevelEnum
from .base_logger import BaseLogger


class SQLLogHandler(logging.Handler):
    """Redirect tortoise SQL logs into BaseLogger."""

    def __init__(self) -> None:
        """
        Initialize the SQLLogHandler.

        This method sets up the Tortoise logger to capture SQL logs and redirect them to the BaseLogger.
        It also sets up the BaseLogger with the instance of the SQLLogHandler.

        :return:
            None
        """
        super().__init__()
        self.base_logger = BaseLogger(instance=self)
        self.tortoise_logger = logging.getLogger("tortoise")
        self.tortoise_logger.setLevel(logging.DEBUG)
        self.tortoise_logger.addHandler(self)

    def emit(self, record: logging.LogRecord) -> None:
        """
        Redirect tortoise SQL logs into BaseLogger.

        This method takes a logging.LogRecord instance as a parameter and formats it into a log message.
        It then calls the BaseLogger's log_function method to log the SQL query with the required
        parameters.

        :param record: The logging.LogRecord instance to log.
        :return: None
        """
        log_msg = self.format(record)
        self.base_logger.log_function(
            log_text="SQL Executed",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.IN_PROCESSING,
            arguments={"sql_log": log_msg},
        )
