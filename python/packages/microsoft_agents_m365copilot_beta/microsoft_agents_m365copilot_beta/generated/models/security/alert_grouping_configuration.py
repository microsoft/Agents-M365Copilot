from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .alert_grouping_fields import AlertGroupingFields
    from .alert_grouping_matching_method import AlertGroupingMatchingMethod
    from .incident_grouping_entity_types import IncidentGroupingEntityTypes

@dataclass
class AlertGroupingConfiguration(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The groupByAlertFields property
    group_by_alert_fields: Optional[AlertGroupingFields] = None
    # The names of custom fields used to group alerts when matchingMethod is selected.
    group_by_custom_fields: Optional[list[str]] = None
    # The groupByEntities property
    group_by_entities: Optional[IncidentGroupingEntityTypes] = None
    # Indicates whether custom alert grouping is enabled. The default is false. This setting doesn't affect automatic incident correlation.
    is_enabled: Optional[bool] = None
    # The period during which alerts are considered for custom grouping. The default is five hours (PT5H). When custom grouping is enabled, the duration must be from five minutes through seven days.
    lookback_duration: Optional[datetime.timedelta] = None
    # The matchingMethod property
    matching_method: Optional[AlertGroupingMatchingMethod] = None
    # The OdataType property
    odata_type: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AlertGroupingConfiguration:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AlertGroupingConfiguration
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AlertGroupingConfiguration()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .alert_grouping_fields import AlertGroupingFields
        from .alert_grouping_matching_method import AlertGroupingMatchingMethod
        from .incident_grouping_entity_types import IncidentGroupingEntityTypes

        from .alert_grouping_fields import AlertGroupingFields
        from .alert_grouping_matching_method import AlertGroupingMatchingMethod
        from .incident_grouping_entity_types import IncidentGroupingEntityTypes

        fields: dict[str, Callable[[Any], None]] = {
            "groupByAlertFields": lambda n : setattr(self, 'group_by_alert_fields', n.get_collection_of_enum_values(AlertGroupingFields)),
            "groupByCustomFields": lambda n : setattr(self, 'group_by_custom_fields', n.get_collection_of_primitive_values(str)),
            "groupByEntities": lambda n : setattr(self, 'group_by_entities', n.get_collection_of_enum_values(IncidentGroupingEntityTypes)),
            "isEnabled": lambda n : setattr(self, 'is_enabled', n.get_bool_value()),
            "lookbackDuration": lambda n : setattr(self, 'lookback_duration', n.get_timedelta_value()),
            "matchingMethod": lambda n : setattr(self, 'matching_method', n.get_enum_value(AlertGroupingMatchingMethod)),
            "@odata.type": lambda n : setattr(self, 'odata_type', n.get_str_value()),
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
        writer.write_enum_value("groupByAlertFields", self.group_by_alert_fields)
        writer.write_collection_of_primitive_values("groupByCustomFields", self.group_by_custom_fields)
        writer.write_enum_value("groupByEntities", self.group_by_entities)
        writer.write_bool_value("isEnabled", self.is_enabled)
        writer.write_timedelta_value("lookbackDuration", self.lookback_duration)
        writer.write_enum_value("matchingMethod", self.matching_method)
        writer.write_str_value("@odata.type", self.odata_type)
        writer.write_additional_data_value(self.additional_data)
    

