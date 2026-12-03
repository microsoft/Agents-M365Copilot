from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .entity import Entity
    from .windows_software_discovery import WindowsSoftwareDiscovery

from .entity import Entity

@dataclass
class WindowsRestrictedSoftware(Entity, Parsable):
    """
    Represents a contained software definition that must not be installed. The entity combines a server-generated identity, an administrator-provided label, and one or more identifiers used to match installed software.
    """
    # Indicates the contained discovery instances used to match this restricted-software definition against software installed on a device. The software is detected when any discovery instance matches. Supports $expand. Read/write.
    discovery_instances: Optional[list[WindowsSoftwareDiscovery]] = None
    # Indicates the administrator-provided label for the restricted software. Used to identify the software when managing the policy; this value does not participate in software matching. Maximum length is 1000 characters. For example: Contoso legacy desktop client. Returned by default. $filter, $search, and $orderby aren't supported. Read/write. Not nullable.
    display_name: Optional[str] = None
    # The OdataType property
    odata_type: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WindowsRestrictedSoftware:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WindowsRestrictedSoftware
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WindowsRestrictedSoftware()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .entity import Entity
        from .windows_software_discovery import WindowsSoftwareDiscovery

        from .entity import Entity
        from .windows_software_discovery import WindowsSoftwareDiscovery

        fields: dict[str, Callable[[Any], None]] = {
            "discoveryInstances": lambda n : setattr(self, 'discovery_instances', n.get_collection_of_object_values(WindowsSoftwareDiscovery)),
            "displayName": lambda n : setattr(self, 'display_name', n.get_str_value()),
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
        writer.write_collection_of_object_values("discoveryInstances", self.discovery_instances)
        writer.write_str_value("displayName", self.display_name)
    

