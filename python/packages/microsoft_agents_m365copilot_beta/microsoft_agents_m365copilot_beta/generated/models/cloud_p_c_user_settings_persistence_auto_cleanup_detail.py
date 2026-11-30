from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .cloud_pc_auto_cleanup_mode import CloudPcAutoCleanupMode

@dataclass
class CloudPCUserSettingsPersistenceAutoCleanupDetail(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Specifies the cleanup mode for detached cloud profiles. This property is a flags enum that supports bitwise combination. Possible values are: none (no automatic cleanup), scheduled (cleanup inactive profiles on a regular schedule), onQuotaExceeded (cleanup only when storage quota is exceeded), unknownFutureValue. The default value is none.
    auto_cleanup_mode: Optional[CloudPcAutoCleanupMode] = None
    # Specifies the number of inactivity days before a detached cloud profile becomes eligible for cleanup. Only applies when autoCleanupMode includes scheduled or onQuotaExceeded. Valid values range from 5 to 365 days. Default value is null. For example, when set to 45, detached profiles inactive for more than 45 days are eligible for cleanup based on the configured mode.
    inactive_profile_retention_days: Optional[int] = None
    # The OdataType property
    odata_type: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CloudPCUserSettingsPersistenceAutoCleanupDetail:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CloudPCUserSettingsPersistenceAutoCleanupDetail
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CloudPCUserSettingsPersistenceAutoCleanupDetail()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .cloud_pc_auto_cleanup_mode import CloudPcAutoCleanupMode

        from .cloud_pc_auto_cleanup_mode import CloudPcAutoCleanupMode

        fields: dict[str, Callable[[Any], None]] = {
            "autoCleanupMode": lambda n : setattr(self, 'auto_cleanup_mode', n.get_collection_of_enum_values(CloudPcAutoCleanupMode)),
            "inactiveProfileRetentionDays": lambda n : setattr(self, 'inactive_profile_retention_days', n.get_int_value()),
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
        writer.write_enum_value("autoCleanupMode", self.auto_cleanup_mode)
        writer.write_int_value("inactiveProfileRetentionDays", self.inactive_profile_retention_days)
        writer.write_str_value("@odata.type", self.odata_type)
        writer.write_additional_data_value(self.additional_data)
    

