from enum import Enum

class MonitorMode(str, Enum):
    MonitorOnly = "monitorOnly",
    ApplyOnce = "applyOnce",
    # A marker value for members added after the release of this API.
    UnknownFutureValue = "unknownFutureValue",

