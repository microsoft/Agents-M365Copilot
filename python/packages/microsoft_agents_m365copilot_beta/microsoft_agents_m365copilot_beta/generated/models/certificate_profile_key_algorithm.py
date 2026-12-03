from enum import Enum

class CertificateProfileKeyAlgorithm(str, Enum):
    # The key algorithm is not known.
    Unknown = "unknown",
    # RSA key algorithm.
    Rsa = "rsa",
    # Elliptic curve key algorithm.
    Ecc = "ecc",
    # Evolvable enumeration sentinel value. Do not use.
    UnknownFutureValue = "unknownFutureValue",

