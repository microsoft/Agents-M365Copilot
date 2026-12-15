from enum import Enum

class ChatMessageMigrationReason(str, Enum):
    ChatToChannelConversion = "chatToChannelConversion",
    Import_ = "import",
    MoveToChannel = "moveToChannel",
    UnknownFutureValue = "unknownFutureValue",

