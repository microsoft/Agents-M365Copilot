from enum import Enum

class PlaceOperationType(str, Enum):
    Upsert = "upsert",
    Delete = "delete",
    UnknownFutureValue = "unknownFutureValue",

