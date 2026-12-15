from enum import Enum

class SnapshotTier(str, Enum):
    # The standard tier for all standard, existing, and legacy snapshots.
    Basic = "basic",
    # The advanced offering with recovery up to 30 days back and improved performance.
    Premium = "premium",
    # Evolvable enumeration sentinel value. Do not use.
    UnknownFutureValue = "unknownFutureValue",

