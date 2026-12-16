from enum import Enum

class ESimProfileErrorDetail(str, Enum):
    # No error.
    None_ = "none",
    # The eSIM card encountered a general failure.
    CardGeneralFailure = "cardGeneralFailure",
    # The confirmation code provided was incorrect.
    ConfirmationCodeIncorrect = "confirmationCodeIncorrect",
    # The confirmation code was missing.
    ConfirmationCodeMissing = "confirmationCodeMissing",
    # The maximum number of retries for the confirmation code was exceeded.
    ConfirmationCodeMaxRetriesExceeded = "confirmationCodeMaxRetriesExceeded",
    # The operation is forbidden by policy.
    ForbiddenByPolicy = "forbiddenByPolicy",
    # The matching ID provided was invalid.
    InvalidMatchingId = "invalidMatchingId",
    # No eligible eSIM profile was found for this device.
    NoEligibleProfileForThisDevice = "noEligibleProfileForThisDevice",
    # There was not enough space on the eSIM card.
    NotEnoughSpaceOnCard = "notEnoughSpaceOnCard",
    # The operation was aborted.
    OperationAborted = "operationAborted",
    # The eSIM profile EID did not match the device.
    ProfileEidMismatch = "profileEidMismatch",
    # The eSIM profile is not available for a new binding.
    ProfileNotAvailableForNewBinding = "profileNotAvailableForNewBinding",
    # The eSIM profile has not been released by the operator.
    ProfileNotReleasedByOperator = "profileNotReleasedByOperator",
    # The remote server encountered a general failure.
    RemoteServerGeneralFailure = "remoteServerGeneralFailure",
    # The remote server was unreachable.
    RemoteServerUnreachable = "remoteServerUnreachable",
    # A timeout occurred while waiting for user consent.
    TimeoutWaitingForUserConsent = "timeoutWaitingForUserConsent",
    # The operation is prohibited by the eSIM profile class.
    OperationProhibitedByProfileClass = "operationProhibitedByProfileClass",
    # The provisioning profile is not present.
    ProvisioningProfileNotPresent = "provisioningProfileNotPresent",
    # There is no corresponding request for this operation.
    NoCorrespondingRequest = "noCorrespondingRequest",
    # A timeout occurred while waiting for a response.
    TimeoutWaitingForResponse = "timeoutWaitingForResponse",
    # The ICCID already exists on the device.
    IccidAlreadyExists = "iccidAlreadyExists",
    # An error occurred while processing the eSIM profile.
    ProfileProcessingError = "profileProcessingError",
    # The remote server is not trusted.
    RemoteServerNotTrusted = "remoteServerNotTrusted",
    # The maximum number of retries for profile download was exceeded.
    ProfileDownloadMaxRetriesExceeded = "profileDownloadMaxRetriesExceeded",
    # The WinHTTP name could not be resolved.
    WinhttpNameNotResolved = "winhttpNameNotResolved",
    # The WinHTTP operation was cancelled.
    WinhttpOperationCancelled = "winhttpOperationCancelled",
    # The status is unspecified.
    StatusUnspecified = "statusUnspecified",
    # The operation is in progress.
    InProgress = "inProgress",
    # The operation is pending user action.
    PendingUserAction = "pendingUserAction",
    # An error occurred while setup was in progress.
    ErrorSetupInProgress = "errorSetupInProgress",
    # The user denied the operation.
    ErrorUserDenied = "errorUserDenied",
    # An internal error occurred.
    InternalError = "internalError",
    # The ICCID was not found.
    ErrorIccIdNotFound = "errorIccIdNotFound",
    # Multiple active eSIMs are present but no slot is available.
    ErrorMultipleActiveEsimsNoAvailableSlot = "errorMultipleActiveEsimsNoAvailableSlot",
    # Evolvable enumeration sentinel value. Do not use.
    UnknownFutureValue = "unknownFutureValue",

