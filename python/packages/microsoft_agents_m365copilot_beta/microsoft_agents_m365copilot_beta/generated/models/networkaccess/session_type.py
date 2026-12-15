from enum import Enum

class SessionType(str, Enum):
    User = "user",
    Agent = "agent",
    UnknownFutureValue = "unknownFutureValue",

