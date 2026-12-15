from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .unified_role import UnifiedRole

@dataclass
class DelegatedAdminCustomerViewpoint(AdditionalDataHolder, Parsable):
    """
    The signed-in user's GDAP role assignments for a delegated admin customer. This viewpoint has no independent identity or route.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The OdataType property
    odata_type: Optional[str] = None
    # The distinct role definition IDs assigned to the signed-in user through qualifying GDAP security-group assignments for this customer. Read-only. Not nullable. Supports $filter (any with eq on roleDefinitionId) only through filterByCurrentUser. Filtering customers by a role doesn't reduce this collection; it retains all qualifying assigned roles.
    unified_roles: Optional[list[UnifiedRole]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> DelegatedAdminCustomerViewpoint:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: DelegatedAdminCustomerViewpoint
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return DelegatedAdminCustomerViewpoint()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .unified_role import UnifiedRole

        from .unified_role import UnifiedRole

        fields: dict[str, Callable[[Any], None]] = {
            "@odata.type": lambda n : setattr(self, 'odata_type', n.get_str_value()),
            "unifiedRoles": lambda n : setattr(self, 'unified_roles', n.get_collection_of_object_values(UnifiedRole)),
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
        writer.write_str_value("@odata.type", self.odata_type)
        writer.write_additional_data_value(self.additional_data)
    

