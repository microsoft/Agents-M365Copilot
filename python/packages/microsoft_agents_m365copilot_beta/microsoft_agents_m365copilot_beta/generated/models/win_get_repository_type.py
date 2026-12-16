from enum import Enum

class WinGetRepositoryType(str, Enum):
    # The Microsoft Store WinGet repository.
    MicrosoftStore = "microsoftStore",
    # The public Windows Package Manager Community WinGet repository.
    WindowsPackageManagerCommunity = "windowsPackageManagerCommunity",
    # Evolvable enumeration sentinel value. Do not use.
    UnknownFutureValue = "unknownFutureValue",

