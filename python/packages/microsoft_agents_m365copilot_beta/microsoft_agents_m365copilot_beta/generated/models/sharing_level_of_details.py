from enum import Enum

class SharingLevelOfDetails(str, Enum):
    Unknown = "unknown",
    None_ = "none",
    Availability = "availability",
    Limited = "limited",
    Full = "full",
    UnknownFutureValue = "unknownFutureValue",

