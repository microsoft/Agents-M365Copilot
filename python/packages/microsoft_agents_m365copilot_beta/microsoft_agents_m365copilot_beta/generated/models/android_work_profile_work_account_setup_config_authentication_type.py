from enum import Enum

class AndroidWorkProfileWorkAccountSetupConfigAuthenticationType(str, Enum):
    # Default. The authentication status of the user on the device isn't enforced.
    NotEnforced = "notEnforced",
    # The device must be managed with a Google-authenticated account associated with the enterprise.
    GoogleAuthenticated = "googleAuthenticated",
    # Evolvable enumeration sentinel value. Do not use.
    UnknownFutureValue = "unknownFutureValue",

