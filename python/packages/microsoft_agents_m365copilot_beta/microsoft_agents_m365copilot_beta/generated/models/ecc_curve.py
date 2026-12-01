from enum import Enum

class EccCurve(str, Enum):
    # NIST P-256 elliptic curve.
    P256 = "p256",
    # NIST P-384 elliptic curve.
    P384 = "p384",
    # NIST P-521 elliptic curve.
    P521 = "p521",
    # Evolvable enumeration sentinel value. Do not use.
    UnknownFutureValue = "unknownFutureValue",

