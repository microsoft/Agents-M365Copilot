from enum import Enum

class CloudCertificationAuthorityCertificateAlgorithm(str, Enum):
    Unknown = "unknown",
    Rsa = "rsa",
    Ecc = "ecc",
    UnknownFutureValue = "unknownFutureValue",

