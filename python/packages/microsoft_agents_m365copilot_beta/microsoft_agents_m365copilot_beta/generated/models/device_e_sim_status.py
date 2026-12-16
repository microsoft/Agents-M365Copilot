from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .entity import Entity
    from .e_sim_profile import ESimProfile

from .entity import Entity

@dataclass
class DeviceESimStatus(Entity, Parsable):
    """
    Represents the eSIM status for a managed device, including all installed eSIM profiles.
    """
    # The eSIM profiles installed on the device. This property is read-only.
    e_sim_profiles: Optional[list[ESimProfile]] = None
    # The date and time that the eSIM status was last synced with Intune. This property is read-only.
    last_sync_date_time: Optional[datetime.datetime] = None
    # The OdataType property
    odata_type: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> DeviceESimStatus:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: DeviceESimStatus
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return DeviceESimStatus()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .entity import Entity
        from .e_sim_profile import ESimProfile

        from .entity import Entity
        from .e_sim_profile import ESimProfile

        fields: dict[str, Callable[[Any], None]] = {
            "eSimProfiles": lambda n : setattr(self, 'e_sim_profiles', n.get_collection_of_object_values(ESimProfile)),
            "lastSyncDateTime": lambda n : setattr(self, 'last_sync_date_time', n.get_datetime_value()),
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
        writer.write_collection_of_object_values("eSimProfiles", self.e_sim_profiles)
    

