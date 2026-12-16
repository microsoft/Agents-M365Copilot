from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .channel_identity import ChannelIdentity
    from .event_message_detail import EventMessageDetail
    from .identity_set import IdentitySet

from .event_message_detail import EventMessageDetail

@dataclass
class ChatToChannelMigrationEventMessageDetail(EventMessageDetail, Parsable):
    # The OdataType property
    odata_type: Optional[str] = "#microsoft.graph.chatToChannelMigrationEventMessageDetail"
    # Identity of the user who initiated the migration. Read-only.
    initiator: Optional[IdentitySet] = None
    # Date and time when the chat was migrated, in UTC. The timestamp uses ISO 8601 format. Read-only.
    migrated_at_date_time: Optional[datetime.datetime] = None
    # ID of the chat that was migrated. Read-only.
    source_chat_id: Optional[str] = None
    # Identity of the channel that the chat was migrated to, and the team that contains it. Read-only.
    target_channel: Optional[ChannelIdentity] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ChatToChannelMigrationEventMessageDetail:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ChatToChannelMigrationEventMessageDetail
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ChatToChannelMigrationEventMessageDetail()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .channel_identity import ChannelIdentity
        from .event_message_detail import EventMessageDetail
        from .identity_set import IdentitySet

        from .channel_identity import ChannelIdentity
        from .event_message_detail import EventMessageDetail
        from .identity_set import IdentitySet

        fields: dict[str, Callable[[Any], None]] = {
            "initiator": lambda n : setattr(self, 'initiator', n.get_object_value(IdentitySet)),
            "migratedAtDateTime": lambda n : setattr(self, 'migrated_at_date_time', n.get_datetime_value()),
            "sourceChatId": lambda n : setattr(self, 'source_chat_id', n.get_str_value()),
            "targetChannel": lambda n : setattr(self, 'target_channel', n.get_object_value(ChannelIdentity)),
        }
        super_fields = super().get_field_deserializers()
        fields.update(super_fields)
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        super().serialize(writer)
        writer.write_object_value("initiator", self.initiator)
        writer.write_datetime_value("migratedAtDateTime", self.migrated_at_date_time)
        writer.write_str_value("sourceChatId", self.source_chat_id)
        writer.write_object_value("targetChannel", self.target_channel)
    

