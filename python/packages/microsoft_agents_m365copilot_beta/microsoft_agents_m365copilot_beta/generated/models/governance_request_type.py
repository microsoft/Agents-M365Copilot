from enum import Enum

class GovernanceRequestType(str, Enum):
    # Represents an initial request to create a governance relationship.
    Initial = "initial",
    # Represents a request to renew an existing governance relationship.
    Renewal = "renewal",
    # This will help in making this enum evolvable and adding more values in the future.
    UnknownFutureValue = "unknownFutureValue",

