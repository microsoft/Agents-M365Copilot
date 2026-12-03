from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .configuration_baseline import ConfigurationBaseline
    from .configuration_monitor import ConfigurationMonitor
    from .external_tenant_monitors import ExternalTenantMonitors
    from .identity_set import IdentitySet

@dataclass
class ConfigurationTemplateVersion(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The baseline property
    baseline: Optional[ConfigurationBaseline] = None
    # The createdBy property
    created_by: Optional[IdentitySet] = None
    # The date and time in ISO 8601 format and UTC. Identifies when the version was created. Read-only. Supports $filter and $orderby.
    created_date_time: Optional[datetime.datetime] = None
    # The OdataType property
    odata_type: Optional[str] = None
    # Read-only references to monitors in other tenants, grouped by tenant. Supports $expand. To include monitor identifiers, use $expand=referencedExternalMonitors($expand=monitors($select=id)). Only the monitor id is available in this nested expansion.
    referenced_external_monitors: Optional[list[ExternalTenantMonitors]] = None
    # The monitors in the template's tenant that reference this version. Read-only; end users can't add or remove references directly. Supports $expand.
    referenced_internal_monitors: Optional[list[ConfigurationMonitor]] = None
    # The identifier of the parent configuration template. Read-only.
    template_id: Optional[str] = None
    # The version identifier and key of this resource. The service assigns sequential string values, such as '1' and '2'. Read-only. Supports $filter and $orderby.
    version: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ConfigurationTemplateVersion:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ConfigurationTemplateVersion
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ConfigurationTemplateVersion()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .configuration_baseline import ConfigurationBaseline
        from .configuration_monitor import ConfigurationMonitor
        from .external_tenant_monitors import ExternalTenantMonitors
        from .identity_set import IdentitySet

        from .configuration_baseline import ConfigurationBaseline
        from .configuration_monitor import ConfigurationMonitor
        from .external_tenant_monitors import ExternalTenantMonitors
        from .identity_set import IdentitySet

        fields: dict[str, Callable[[Any], None]] = {
            "baseline": lambda n : setattr(self, 'baseline', n.get_object_value(ConfigurationBaseline)),
            "createdBy": lambda n : setattr(self, 'created_by', n.get_object_value(IdentitySet)),
            "createdDateTime": lambda n : setattr(self, 'created_date_time', n.get_datetime_value()),
            "@odata.type": lambda n : setattr(self, 'odata_type', n.get_str_value()),
            "referencedExternalMonitors": lambda n : setattr(self, 'referenced_external_monitors', n.get_collection_of_object_values(ExternalTenantMonitors)),
            "referencedInternalMonitors": lambda n : setattr(self, 'referenced_internal_monitors', n.get_collection_of_object_values(ConfigurationMonitor)),
            "templateId": lambda n : setattr(self, 'template_id', n.get_str_value()),
            "version": lambda n : setattr(self, 'version', n.get_str_value()),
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
        writer.write_object_value("baseline", self.baseline)
        writer.write_object_value("createdBy", self.created_by)
        writer.write_str_value("@odata.type", self.odata_type)
        writer.write_collection_of_object_values("referencedExternalMonitors", self.referenced_external_monitors)
        writer.write_collection_of_object_values("referencedInternalMonitors", self.referenced_internal_monitors)
        writer.write_additional_data_value(self.additional_data)
    

