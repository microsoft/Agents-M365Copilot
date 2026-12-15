from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .configuration_monitor import ConfigurationMonitor

@dataclass
class ExternalTenantMonitors(AdditionalDataHolder, Parsable):
    """
    Represents monitors from an external tenant that reference a template version.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The monitors in the external tenant that reference the template version. Read-only. When expanded through referencedExternalMonitors, only $select=id is supported.
    monitors: Optional[list[ConfigurationMonitor]] = None
    # The OdataType property
    odata_type: Optional[str] = None
    # The identifier of the tenant that owns the referenced monitors. The key of this resource. Read-only.
    tenant_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ExternalTenantMonitors:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ExternalTenantMonitors
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ExternalTenantMonitors()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .configuration_monitor import ConfigurationMonitor

        from .configuration_monitor import ConfigurationMonitor

        fields: dict[str, Callable[[Any], None]] = {
            "monitors": lambda n : setattr(self, 'monitors', n.get_collection_of_object_values(ConfigurationMonitor)),
            "@odata.type": lambda n : setattr(self, 'odata_type', n.get_str_value()),
            "tenantId": lambda n : setattr(self, 'tenant_id', n.get_str_value()),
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
        writer.write_collection_of_object_values("monitors", self.monitors)
        writer.write_str_value("@odata.type", self.odata_type)
        writer.write_str_value("tenantId", self.tenant_id)
        writer.write_additional_data_value(self.additional_data)
    

