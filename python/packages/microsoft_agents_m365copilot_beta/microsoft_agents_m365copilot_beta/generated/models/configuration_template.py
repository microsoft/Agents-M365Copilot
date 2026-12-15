from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .configuration_template_version import ConfigurationTemplateVersion
    from .entity import Entity
    from .identity_set import IdentitySet

from .entity import Entity

@dataclass
class ConfigurationTemplate(Entity, Parsable):
    # The createdBy property
    created_by: Optional[IdentitySet] = None
    # The date and time in ISO 8601 format and UTC. Read-only. Supports $filter and $orderby.
    created_date_time: Optional[datetime.datetime] = None
    # The description of the template.
    description: Optional[str] = None
    # The display name of the template.
    display_name: Optional[str] = None
    # The lastModifiedBy property
    last_modified_by: Optional[IdentitySet] = None
    # The date and time in ISO 8601 format and UTC. Identifies when the template was last modified. Read-only.
    last_modified_date_time: Optional[datetime.datetime] = None
    # The OdataType property
    odata_type: Optional[str] = None
    # The identifier of the tenant that owns the template. Read-only. Supports $filter.
    tenant_id: Optional[str] = None
    # The versions of the template. Each version contains a baseline. Supports $expand, including nested expansion of baseline.
    versions: Optional[list[ConfigurationTemplateVersion]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ConfigurationTemplate:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ConfigurationTemplate
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ConfigurationTemplate()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .configuration_template_version import ConfigurationTemplateVersion
        from .entity import Entity
        from .identity_set import IdentitySet

        from .configuration_template_version import ConfigurationTemplateVersion
        from .entity import Entity
        from .identity_set import IdentitySet

        fields: dict[str, Callable[[Any], None]] = {
            "createdBy": lambda n : setattr(self, 'created_by', n.get_object_value(IdentitySet)),
            "createdDateTime": lambda n : setattr(self, 'created_date_time', n.get_datetime_value()),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "displayName": lambda n : setattr(self, 'display_name', n.get_str_value()),
            "lastModifiedBy": lambda n : setattr(self, 'last_modified_by', n.get_object_value(IdentitySet)),
            "lastModifiedDateTime": lambda n : setattr(self, 'last_modified_date_time', n.get_datetime_value()),
            "tenantId": lambda n : setattr(self, 'tenant_id', n.get_str_value()),
            "versions": lambda n : setattr(self, 'versions', n.get_collection_of_object_values(ConfigurationTemplateVersion)),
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
        writer.write_object_value("createdBy", self.created_by)
        writer.write_str_value("description", self.description)
        writer.write_str_value("displayName", self.display_name)
        writer.write_object_value("lastModifiedBy", self.last_modified_by)
        writer.write_collection_of_object_values("versions", self.versions)
    

