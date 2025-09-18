from common.enums.log_function_state_enum import LogFunctionStateEnum

from .base_logger import BaseLogger

state_messages: dict = {
    LogFunctionStateEnum.ENTRY: "Execution started",
    LogFunctionStateEnum.EXIT: "Executed",
    LogFunctionStateEnum.IN_PROCESSING: "Processing",
    LogFunctionStateEnum.ERROR: "Error in",
}
