from enum import Enum

class PremiumPlanStatus(str, Enum):
    Disabled = "disabled",
    Enabled = "enabled",
    ProtectionPaused = "protectionPaused",
    BillingStopped = "billingStopped",
    UnknownFutureValue = "unknownFutureValue",

