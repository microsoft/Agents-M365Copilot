from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .windows_software_discovery import WindowsSoftwareDiscovery

from .windows_software_discovery import WindowsSoftwareDiscovery

@dataclass
class WindowsPackageFullNameDiscovery(WindowsSoftwareDiscovery, Parsable):
    """
    Represents a discovery identifier for an MSIX or AppX package. The device matches this discovery instance when an installed package has the configured package full name.
    """
    # The OdataType property
    odata_type: Optional[str] = "#microsoft.graph.windowsPackageFullNameDiscovery"
    # Indicates the full name of an MSIX or AppX package. Used to match this discovery instance to an installed package. The value is the package full name reported by Windows inventory and includes the package identity name, version, architecture, resource identifier, and publisher identifier. For example: TestApp_1.0.0.0_x64__8wekyb3d8bbwe. Returned by default. $filter, $search, and $orderby aren't supported. Read/write. Not nullable.
    package_full_name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WindowsPackageFullNameDiscovery:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WindowsPackageFullNameDiscovery
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WindowsPackageFullNameDiscovery()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .windows_software_discovery import WindowsSoftwareDiscovery

        from .windows_software_discovery import WindowsSoftwareDiscovery

        fields: dict[str, Callable[[Any], None]] = {
            "packageFullName": lambda n : setattr(self, 'package_full_name', n.get_str_value()),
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
        writer.write_str_value("packageFullName", self.package_full_name)
    

