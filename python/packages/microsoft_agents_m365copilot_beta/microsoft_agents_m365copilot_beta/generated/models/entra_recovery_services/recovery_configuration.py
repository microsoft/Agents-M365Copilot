from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from ..entity import Entity
    from .premium_plan_configuration import PremiumPlanConfiguration

from ..entity import Entity

@dataclass
class RecoveryConfiguration(Entity, Parsable):
    """
    Represents the tenant's Microsoft Entra Backup and Recovery configuration.
    """
    # The lastModifiedDateTime property
    last_modified_date_time: Optional[datetime.datetime] = None
    # The OdataType property
    odata_type: Optional[str] = None
    # Represents the tenant's Microsoft Entra Backup Premium plan configuration.
    premium_plan: Optional[PremiumPlanConfiguration] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> RecoveryConfiguration:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: RecoveryConfiguration
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return RecoveryConfiguration()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from ..entity import Entity
        from .premium_plan_configuration import PremiumPlanConfiguration

        from ..entity import Entity
        from .premium_plan_configuration import PremiumPlanConfiguration

        fields: dict[str, Callable[[Any], None]] = {
            "lastModifiedDateTime": lambda n : setattr(self, 'last_modified_date_time', n.get_datetime_value()),
            "premiumPlan": lambda n : setattr(self, 'premium_plan', n.get_object_value(PremiumPlanConfiguration)),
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
        writer.write_object_value("premiumPlan", self.premium_plan)
    

