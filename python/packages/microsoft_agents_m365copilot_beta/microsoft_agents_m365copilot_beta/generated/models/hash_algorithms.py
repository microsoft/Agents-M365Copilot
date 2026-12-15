from enum import Enum

class HashAlgorithms(str, Enum):
    # SHA-1 Hash Algorithm.
    Sha1 = "sha1",
    # SHA-2 Hash Algorithm.
    Sha2 = "sha2",
    # SHA-384 Hash Algorithm.
    Sha384 = "sha384",
    # SHA-512 Hash Algorithm.
    Sha512 = "sha512",

