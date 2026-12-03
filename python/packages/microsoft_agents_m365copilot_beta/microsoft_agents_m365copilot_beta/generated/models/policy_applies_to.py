from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .policy_applicable_operations import PolicyApplicableOperations

@dataclass
class PolicyAppliesTo(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Indicates whether applicability includes derived resource types. The default is true for resource targets. Action targets use exact matching; omit includeDerivedTypes from the metadata selector for action targets. Read-only.
    include_derived_types: Optional[bool] = None
    # The OdataType property
    odata_type: Optional[str] = None
    # The operations property
    operations: Optional[PolicyApplicableOperations] = None
    # The entity type name or fully qualified action name extracted from metadata.selector.resourceName, such as microsoft.graph.application or microsoft.graph.application/microsoft.graph.addPassword. Supports $filter (eq) through rule/appliesTo/resourceName on policy definitions. Read-only.
    resource_name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PolicyAppliesTo:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PolicyAppliesTo
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PolicyAppliesTo()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .policy_applicable_operations import PolicyApplicableOperations

        from .policy_applicable_operations import PolicyApplicableOperations

        fields: dict[str, Callable[[Any], None]] = {
            "includeDerivedTypes": lambda n : setattr(self, 'include_derived_types', n.get_bool_value()),
            "@odata.type": lambda n : setattr(self, 'odata_type', n.get_str_value()),
            "operations": lambda n : setattr(self, 'operations', n.get_collection_of_enum_values(PolicyApplicableOperations)),
            "resourceName": lambda n : setattr(self, 'resource_name', n.get_str_value()),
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
        writer.write_bool_value("includeDerivedTypes", self.include_derived_types)
        writer.write_str_value("@odata.type", self.odata_type)
        writer.write_enum_value("operations", self.operations)
        writer.write_str_value("resourceName", self.resource_name)
        writer.write_additional_data_value(self.additional_data)
    

