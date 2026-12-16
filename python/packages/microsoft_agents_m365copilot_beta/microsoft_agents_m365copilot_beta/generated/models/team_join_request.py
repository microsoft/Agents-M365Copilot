from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .entity import Entity
    from .identity_set import IdentitySet

from .entity import Entity

@dataclass
class TeamJoinRequest(Entity, Parsable):
    # The OdataType property
    odata_type: Optional[str] = None
    # The requester property
    requester: Optional[IdentitySet] = None
    # The sponsors property
    sponsors: Optional[list[IdentitySet]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> TeamJoinRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: TeamJoinRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return TeamJoinRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .entity import Entity
        from .identity_set import IdentitySet

        from .entity import Entity
        from .identity_set import IdentitySet

        fields: dict[str, Callable[[Any], None]] = {
            "requester": lambda n : setattr(self, 'requester', n.get_object_value(IdentitySet)),
            "sponsors": lambda n : setattr(self, 'sponsors', n.get_collection_of_object_values(IdentitySet)),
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
        writer.write_object_value("requester", self.requester)
        writer.write_collection_of_object_values("sponsors", self.sponsors)
    

