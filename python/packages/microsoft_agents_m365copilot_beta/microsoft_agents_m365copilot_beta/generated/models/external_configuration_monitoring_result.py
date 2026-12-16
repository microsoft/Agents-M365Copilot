from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .configuration_monitoring_result import ConfigurationMonitoringResult

from .configuration_monitoring_result import ConfigurationMonitoringResult

@dataclass
class ExternalConfigurationMonitoringResult(ConfigurationMonitoringResult, Parsable):
    # The OdataType property
    odata_type: Optional[str] = None
    # The statusDetail property
    status_detail: Optional[str] = None
    # The tenantDisplayName property
    tenant_display_name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ExternalConfigurationMonitoringResult:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ExternalConfigurationMonitoringResult
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ExternalConfigurationMonitoringResult()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .configuration_monitoring_result import ConfigurationMonitoringResult

        from .configuration_monitoring_result import ConfigurationMonitoringResult

        fields: dict[str, Callable[[Any], None]] = {
            "statusDetail": lambda n : setattr(self, 'status_detail', n.get_str_value()),
            "tenantDisplayName": lambda n : setattr(self, 'tenant_display_name', n.get_str_value()),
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
    

