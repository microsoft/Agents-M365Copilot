from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .chat_message_migration_reason import ChatMessageMigrationReason
    from .migration_source import MigrationSource

@dataclass
class MigrationDetails(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Date and time of the migration, in UTC. The timestamp uses ISO 8601 format. Read-only.
    migrated_at_date_time: Optional[datetime.datetime] = None
    # The migrationReason property
    migration_reason: Optional[ChatMessageMigrationReason] = None
    # The source of the migration. Read-only.
    migration_source: Optional[MigrationSource] = None
    # The OdataType property
    odata_type: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> MigrationDetails:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: MigrationDetails
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return MigrationDetails()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .chat_message_migration_reason import ChatMessageMigrationReason
        from .migration_source import MigrationSource

        from .chat_message_migration_reason import ChatMessageMigrationReason
        from .migration_source import MigrationSource

        fields: dict[str, Callable[[Any], None]] = {
            "migratedAtDateTime": lambda n : setattr(self, 'migrated_at_date_time', n.get_datetime_value()),
            "migrationReason": lambda n : setattr(self, 'migration_reason', n.get_enum_value(ChatMessageMigrationReason)),
            "migrationSource": lambda n : setattr(self, 'migration_source', n.get_object_value(MigrationSource)),
            "@odata.type": lambda n : setattr(self, 'odata_type', n.get_str_value()),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_datetime_value("migratedAtDateTime", self.migrated_at_date_time)
        writer.write_enum_value("migrationReason", self.migration_reason)
        writer.write_object_value("migrationSource", self.migration_source)
        writer.write_str_value("@odata.type", self.odata_type)
        writer.write_additional_data_value(self.additional_data)
    

