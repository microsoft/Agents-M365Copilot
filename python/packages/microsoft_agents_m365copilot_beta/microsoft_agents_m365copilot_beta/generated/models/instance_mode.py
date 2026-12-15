from enum import Enum

class InstanceMode(str, Enum):
    MultiInstance = "multiInstance",
    SingleInstance = "singleInstance",
    UnknownFutureValue = "unknownFutureValue",

