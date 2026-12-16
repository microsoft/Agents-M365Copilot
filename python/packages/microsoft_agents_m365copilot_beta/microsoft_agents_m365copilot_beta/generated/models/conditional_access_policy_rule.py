from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .conditional_access_condition_set import ConditionalAccessConditionSet
    from .conditional_access_policy_rule_controls import ConditionalAccessPolicyRuleControls
    from .conditional_access_policy_state import ConditionalAccessPolicyState
    from .entity import Entity

from .entity import Entity

@dataclass
class ConditionalAccessPolicyRule(Entity, Parsable):
    # The conditions specific to the rule. During evaluation, these conditions are combined with the parent plan's sharedConditions property to determine the rule's effective targeting.
    conditions: Optional[ConditionalAccessConditionSet] = None
    # The controls property
    controls: Optional[ConditionalAccessPolicyRuleControls] = None
    # A free-text description of the rule's purpose.
    description: Optional[str] = None
    # The administrator-defined display name for the rule.
    display_name: Optional[str] = None
    # The OdataType property
    odata_type: Optional[str] = None
    # The state property
    state: Optional[ConditionalAccessPolicyState] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ConditionalAccessPolicyRule:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ConditionalAccessPolicyRule
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ConditionalAccessPolicyRule()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .conditional_access_condition_set import ConditionalAccessConditionSet
        from .conditional_access_policy_rule_controls import ConditionalAccessPolicyRuleControls
        from .conditional_access_policy_state import ConditionalAccessPolicyState
        from .entity import Entity

        from .conditional_access_condition_set import ConditionalAccessConditionSet
        from .conditional_access_policy_rule_controls import ConditionalAccessPolicyRuleControls
        from .conditional_access_policy_state import ConditionalAccessPolicyState
        from .entity import Entity

        fields: dict[str, Callable[[Any], None]] = {
            "conditions": lambda n : setattr(self, 'conditions', n.get_object_value(ConditionalAccessConditionSet)),
            "controls": lambda n : setattr(self, 'controls', n.get_object_value(ConditionalAccessPolicyRuleControls)),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "displayName": lambda n : setattr(self, 'display_name', n.get_str_value()),
            "state": lambda n : setattr(self, 'state', n.get_enum_value(ConditionalAccessPolicyState)),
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
        writer.write_object_value("conditions", self.conditions)
        writer.write_object_value("controls", self.controls)
        writer.write_str_value("description", self.description)
        writer.write_str_value("displayName", self.display_name)
        writer.write_enum_value("state", self.state)
    

