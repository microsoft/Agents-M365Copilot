from enum import Enum

class FeatureToggleState(str, Enum):
    Enabled = "enabled",
    Disabled = "disabled",
    ReportOnly = "reportOnly",
    NotConfigured = "notConfigured",
    UnknownFutureValue = "unknownFutureValue",

