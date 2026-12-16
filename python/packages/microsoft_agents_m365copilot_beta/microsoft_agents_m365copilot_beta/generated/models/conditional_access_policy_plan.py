from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .conditional_access_condition_set import ConditionalAccessConditionSet
    from .conditional_access_policy_rule import ConditionalAccessPolicyRule
    from .policy_deletable_item import PolicyDeletableItem

from .policy_deletable_item import PolicyDeletableItem

@dataclass
class ConditionalAccessPolicyPlan(PolicyDeletableItem, Parsable):
    # The OdataType property
    odata_type: Optional[str] = "#microsoft.graph.conditionalAccessPolicyPlan"
    # The date and time the plan was created, in UTC. Read-only.
    created_date_time: Optional[datetime.datetime] = None
    # A free-text description of the plan's purpose and scope.
    description: Optional[str] = None
    # The administrator-defined display name for the plan.
    display_name: Optional[str] = None
    # The unique identifier for the plan. Read-only. Inherits from entity.
    id: Optional[str] = None
    # The date and time the plan was last modified, in UTC. Read-only.
    modified_date_time: Optional[datetime.datetime] = None
    # The IDs of users and groups recorded as metadata owners of the plan. Does not grant any role or permission to the plan.
    owners: Optional[list[str]] = None
    # The unordered collection of rules contained in the plan. Each rule defines scenario-specific conditions and enforcement controls.
    rules: Optional[list[ConditionalAccessPolicyRule]] = None
    # The conditions that apply to every rule in the plan. During evaluation, these conditions are combined with each rule's conditions property; rules can add conditions but can't remove plan-level conditions.
    shared_conditions: Optional[ConditionalAccessConditionSet] = None
    # The administrator-defined tags used to categorize and organize the plan.
    tags: Optional[list[str]] = None
    # The identifier of the Microsoft-managed template from which the plan was created. The value is null for custom plans.
    template_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ConditionalAccessPolicyPlan:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ConditionalAccessPolicyPlan
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ConditionalAccessPolicyPlan()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .conditional_access_condition_set import ConditionalAccessConditionSet
        from .conditional_access_policy_rule import ConditionalAccessPolicyRule
        from .policy_deletable_item import PolicyDeletableItem

        from .conditional_access_condition_set import ConditionalAccessConditionSet
        from .conditional_access_policy_rule import ConditionalAccessPolicyRule
        from .policy_deletable_item import PolicyDeletableItem

        fields: dict[str, Callable[[Any], None]] = {
            "createdDateTime": lambda n : setattr(self, 'created_date_time', n.get_datetime_value()),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "displayName": lambda n : setattr(self, 'display_name', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "modifiedDateTime": lambda n : setattr(self, 'modified_date_time', n.get_datetime_value()),
            "owners": lambda n : setattr(self, 'owners', n.get_collection_of_primitive_values(str)),
            "rules": lambda n : setattr(self, 'rules', n.get_collection_of_object_values(ConditionalAccessPolicyRule)),
            "sharedConditions": lambda n : setattr(self, 'shared_conditions', n.get_object_value(ConditionalAccessConditionSet)),
            "tags": lambda n : setattr(self, 'tags', n.get_collection_of_primitive_values(str)),
            "templateId": lambda n : setattr(self, 'template_id', n.get_str_value()),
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
        writer.write_datetime_value("createdDateTime", self.created_date_time)
        writer.write_str_value("description", self.description)
        writer.write_str_value("displayName", self.display_name)
        writer.write_str_value("id", self.id)
        writer.write_datetime_value("modifiedDateTime", self.modified_date_time)
        writer.write_collection_of_primitive_values("owners", self.owners)
        writer.write_collection_of_object_values("rules", self.rules)
        writer.write_object_value("sharedConditions", self.shared_conditions)
        writer.write_collection_of_primitive_values("tags", self.tags)
        writer.write_str_value("templateId", self.template_id)
    

