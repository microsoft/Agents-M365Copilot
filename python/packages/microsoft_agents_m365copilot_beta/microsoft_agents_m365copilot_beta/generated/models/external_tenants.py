from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .entity import Entity
    from .external_configuration_drift import ExternalConfigurationDrift
    from .external_configuration_monitor import ExternalConfigurationMonitor
    from .external_configuration_monitoring_result import ExternalConfigurationMonitoringResult

from .entity import Entity

@dataclass
class ExternalTenants(Entity, Parsable):
    # The configurationDrifts property
    configuration_drifts: Optional[list[ExternalConfigurationDrift]] = None
    # The configurationMonitoringResults property
    configuration_monitoring_results: Optional[list[ExternalConfigurationMonitoringResult]] = None
    # The configurationMonitors property
    configuration_monitors: Optional[list[ExternalConfigurationMonitor]] = None
    # The OdataType property
    odata_type: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ExternalTenants:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ExternalTenants
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ExternalTenants()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .entity import Entity
        from .external_configuration_drift import ExternalConfigurationDrift
        from .external_configuration_monitor import ExternalConfigurationMonitor
        from .external_configuration_monitoring_result import ExternalConfigurationMonitoringResult

        from .entity import Entity
        from .external_configuration_drift import ExternalConfigurationDrift
        from .external_configuration_monitor import ExternalConfigurationMonitor
        from .external_configuration_monitoring_result import ExternalConfigurationMonitoringResult

        fields: dict[str, Callable[[Any], None]] = {
            "configurationDrifts": lambda n : setattr(self, 'configuration_drifts', n.get_collection_of_object_values(ExternalConfigurationDrift)),
            "configurationMonitoringResults": lambda n : setattr(self, 'configuration_monitoring_results', n.get_collection_of_object_values(ExternalConfigurationMonitoringResult)),
            "configurationMonitors": lambda n : setattr(self, 'configuration_monitors', n.get_collection_of_object_values(ExternalConfigurationMonitor)),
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
        writer.write_collection_of_object_values("configurationDrifts", self.configuration_drifts)
        writer.write_collection_of_object_values("configurationMonitoringResults", self.configuration_monitoring_results)
        writer.write_collection_of_object_values("configurationMonitors", self.configuration_monitors)
    

