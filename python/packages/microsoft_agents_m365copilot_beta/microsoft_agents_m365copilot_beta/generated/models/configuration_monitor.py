from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .configuration_baseline import ConfigurationBaseline
    from .configuration_template_version import ConfigurationTemplateVersion
    from .entity import Entity
    from .external_configuration_monitor import ExternalConfigurationMonitor
    from .identity_set import IdentitySet
    from .monitor_mode import MonitorMode
    from .monitor_status import MonitorStatus
    from .open_complex_dictionary_type import OpenComplexDictionaryType

from .entity import Entity

@dataclass
class ConfigurationMonitor(Entity, Parsable):
    # The baseline property
    baseline: Optional[ConfigurationBaseline] = None
    # The createdBy property
    created_by: Optional[IdentitySet] = None
    # The date and time when the monitor was created. The timestamp type represents date and time information using ISO 8601 format and is always in UTC. For example, midnight UTC on Jan 1, 2014 is 2014-01-01T00:00:00Z. Supports $filter (eq, ne, ge, le) and $orderby.
    created_date_time: Optional[datetime.datetime] = None
    # User-friendly description of the monitor given by the user. Supports $filter (eq, ne, startsWith) and $orderby.
    description: Optional[str] = None
    # User-friendly name given by the user to the monitor. Supports $filter (eq, ne, startsWith) and $orderby.
    display_name: Optional[str] = None
    # The reason for the monitor's inactivation. Requires $select to retrieve.
    inactivation_reason: Optional[str] = None
    # The lastModifiedBy property
    last_modified_by: Optional[IdentitySet] = None
    # The date and time when the monitor was last modified. If no modifications are made to the monitor, it's the same as createdDateTime. The timestamp type represents date and time information using ISO 8601 format and is always in UTC. For example, midnight UTC on Jan 1, 2014 is 2014-01-01T00:00:00Z. Supports $filter (eq, ne, ge, le) and $orderby.
    last_modified_date_time: Optional[datetime.datetime] = None
    # The mode property
    mode: Optional[MonitorMode] = None
    # Frequency at which a monitorOnly monitor runs. The default frequency is six hours. Regardless of when you create or update a monitorOnly monitor, it gets triggered within the next 6 hours. Currently, monitors are picked up at fixed times: 6 AM, 12 PM, 6 PM, and 12 AM (all in GMT). For example, if you create a monitor at 9 AM, it gets triggered around 12 PM. If you update a monitor at 4 PM, it gets triggered around 6 PM. This schedule doesn't apply to applyOnce monitors.
    monitor_run_frequency_in_hours: Optional[int] = None
    # The OdataType property
    odata_type: Optional[str] = None
    # Key-value pairs that contain parameter values which might be used in the baseline. Requires $select to retrieve.
    parameters: Optional[OpenComplexDictionaryType] = None
    # The runningOnBehalfOf property
    running_on_behalf_of: Optional[IdentitySet] = None
    # The status property
    status: Optional[MonitorStatus] = None
    # The template version referenced by the monitor. Supply templateId and version inline when creating a template-linked monitor. Supports $expand; cross-tenant expansion requires $select=version,templateId. Direct writes to the /template navigation endpoint aren't supported.
    template: Optional[ConfigurationTemplateVersion] = None
    # The identifier of the tenant that owns the referenced template. For a template in the same tenant, the service populates this property automatically. Supports $filter.
    template_owner_tenant_id: Optional[str] = None
    # Globally unique identifier (GUID) of the tenant for which the monitor runs. Fetched automatically by the system. Supports $filter (eq, ne).
    tenant_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ConfigurationMonitor:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ConfigurationMonitor
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        try:
            child_node = parse_node.get_child_node("@odata.type")
            mapping_value = child_node.get_str_value() if child_node else None
        except AttributeError:
            mapping_value = None
        if not mapping_value:
            return ConfigurationMonitor()
        if mapping_value.casefold() == "#microsoft.graph.externalConfigurationMonitor".casefold():
            from .external_configuration_monitor import ExternalConfigurationMonitor

            return ExternalConfigurationMonitor()
        return ConfigurationMonitor()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .configuration_baseline import ConfigurationBaseline
        from .configuration_template_version import ConfigurationTemplateVersion
        from .entity import Entity
        from .external_configuration_monitor import ExternalConfigurationMonitor
        from .identity_set import IdentitySet
        from .monitor_mode import MonitorMode
        from .monitor_status import MonitorStatus
        from .open_complex_dictionary_type import OpenComplexDictionaryType

        from .configuration_baseline import ConfigurationBaseline
        from .configuration_template_version import ConfigurationTemplateVersion
        from .entity import Entity
        from .external_configuration_monitor import ExternalConfigurationMonitor
        from .identity_set import IdentitySet
        from .monitor_mode import MonitorMode
        from .monitor_status import MonitorStatus
        from .open_complex_dictionary_type import OpenComplexDictionaryType

        fields: dict[str, Callable[[Any], None]] = {
            "baseline": lambda n : setattr(self, 'baseline', n.get_object_value(ConfigurationBaseline)),
            "createdBy": lambda n : setattr(self, 'created_by', n.get_object_value(IdentitySet)),
            "createdDateTime": lambda n : setattr(self, 'created_date_time', n.get_datetime_value()),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "displayName": lambda n : setattr(self, 'display_name', n.get_str_value()),
            "inactivationReason": lambda n : setattr(self, 'inactivation_reason', n.get_str_value()),
            "lastModifiedBy": lambda n : setattr(self, 'last_modified_by', n.get_object_value(IdentitySet)),
            "lastModifiedDateTime": lambda n : setattr(self, 'last_modified_date_time', n.get_datetime_value()),
            "mode": lambda n : setattr(self, 'mode', n.get_enum_value(MonitorMode)),
            "monitorRunFrequencyInHours": lambda n : setattr(self, 'monitor_run_frequency_in_hours', n.get_int_value()),
            "parameters": lambda n : setattr(self, 'parameters', n.get_object_value(OpenComplexDictionaryType)),
            "runningOnBehalfOf": lambda n : setattr(self, 'running_on_behalf_of', n.get_object_value(IdentitySet)),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(MonitorStatus)),
            "template": lambda n : setattr(self, 'template', n.get_object_value(ConfigurationTemplateVersion)),
            "templateOwnerTenantId": lambda n : setattr(self, 'template_owner_tenant_id', n.get_str_value()),
            "tenantId": lambda n : setattr(self, 'tenant_id', n.get_str_value()),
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
        writer.write_object_value("baseline", self.baseline)
        writer.write_object_value("createdBy", self.created_by)
        writer.write_str_value("description", self.description)
        writer.write_str_value("displayName", self.display_name)
        writer.write_object_value("lastModifiedBy", self.last_modified_by)
        writer.write_enum_value("mode", self.mode)
        writer.write_object_value("parameters", self.parameters)
        writer.write_object_value("runningOnBehalfOf", self.running_on_behalf_of)
        writer.write_enum_value("status", self.status)
        writer.write_object_value("template", self.template)
        writer.write_str_value("templateOwnerTenantId", self.template_owner_tenant_id)
    

