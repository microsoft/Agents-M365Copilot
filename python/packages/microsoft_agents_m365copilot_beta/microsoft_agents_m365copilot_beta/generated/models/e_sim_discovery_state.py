from enum import Enum

class ESimDiscoveryState(str, Enum):
    # Unknown state.
    Unknown = "unknown",
    # The discovery operation has been requested.
    Requested = "requested",
    # The discovery operation is executing.
    Executing = "executing",
    # The discovery operation has completed successfully.
    Completed = "completed",
    # The discovery operation has failed.
    Failed = "failed",
    # Evolvable enumeration sentinel value. Do not use.
    UnknownFutureValue = "unknownFutureValue",

