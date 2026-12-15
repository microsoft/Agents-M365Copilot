from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .device_compliance_policy import DeviceCompliancePolicy
    from .windows_restricted_software import WindowsRestrictedSoftware

from .device_compliance_policy import DeviceCompliancePolicy

@dataclass
class WindowsSoftwareCompliancePolicy(DeviceCompliancePolicy, Parsable):
    """
    Represents a Windows 10 and later compliance policy that identifies software that must not be installed. A device is noncompliant when installed software matches any MSI product code or package full name configured in the restrictedSoftwareItems collection.
    """
    # The OdataType property
    odata_type: Optional[str] = "#microsoft.graph.windowsSoftwareCompliancePolicy"
    # Indicates the contained restricted-software definitions evaluated by this policy. Each definition is independently addressable within the policy. A device is noncompliant when any configured discovery identifier matches installed software on the device. Supports $expand. Read/write.
    restricted_software_items: Optional[list[WindowsRestrictedSoftware]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WindowsSoftwareCompliancePolicy:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WindowsSoftwareCompliancePolicy
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WindowsSoftwareCompliancePolicy()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .device_compliance_policy import DeviceCompliancePolicy
        from .windows_restricted_software import WindowsRestrictedSoftware

        from .device_compliance_policy import DeviceCompliancePolicy
        from .windows_restricted_software import WindowsRestrictedSoftware

        fields: dict[str, Callable[[Any], None]] = {
            "restrictedSoftwareItems": lambda n : setattr(self, 'restricted_software_items', n.get_collection_of_object_values(WindowsRestrictedSoftware)),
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
        writer.write_collection_of_object_values("restrictedSoftwareItems", self.restricted_software_items)
    

