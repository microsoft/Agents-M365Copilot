from enum import Enum

class CostManagementBillingInstrumentProvisioningStatus(str, Enum):
    # Azure resource provisioning completed. Does not imply policy enablement, permanentauthorization, or ongoing resource health.
    Succeeded = "succeeded",
    # Azure resource provisioning is in progress.
    InProgress = "inProgress",
    # Azure resource provisioning failed.
    Failed = "failed",
    # A marker value for members added after the release of this API.
    UnknownFutureValue = "unknownFutureValue",

