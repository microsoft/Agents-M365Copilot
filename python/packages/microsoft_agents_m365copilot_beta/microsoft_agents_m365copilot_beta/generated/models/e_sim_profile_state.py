from enum import Enum

class ESimProfileState(str, Enum):
    # Unknown state.
    Unknown = "unknown",
    # The eSIM profile is being installed.
    Installing = "installing",
    # The eSIM profile has been successfully installed.
    Installed = "installed",
    # The eSIM profile is being deleted.
    Deleting = "deleting",
    # An error occurred while processing the eSIM profile.
    Error = "error",
    # Evolvable enumeration sentinel value. Do not use.
    UnknownFutureValue = "unknownFutureValue",

