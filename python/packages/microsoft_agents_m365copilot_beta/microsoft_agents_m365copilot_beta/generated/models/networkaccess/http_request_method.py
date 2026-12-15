from enum import Enum

class HttpRequestMethod(str, Enum):
    Get = "get",
    Post = "post",
    Patch = "patch",
    Put = "put",
    Delete = "delete",
    UnknownFutureValue = "unknownFutureValue",

