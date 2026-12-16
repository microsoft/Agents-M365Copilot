from enum import Enum

class AlertGroupingFields(str, Enum):
    None_ = "none",
    DisplayName = "displayName",
    Severity = "severity",
    UnknownFutureValue = "unknownFutureValue",

