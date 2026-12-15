from enum import Enum

class HuntingFunctionType(str, Enum):
    DefenderBuiltinFunction = "defenderBuiltinFunction",
    LogAnalyticsBuiltinFunction = "logAnalyticsBuiltinFunction",
    DefenderSavedFunction = "defenderSavedFunction",
    LogAnalyticsSavedFunction = "logAnalyticsSavedFunction",
    UnknownFutureValue = "unknownFutureValue",

