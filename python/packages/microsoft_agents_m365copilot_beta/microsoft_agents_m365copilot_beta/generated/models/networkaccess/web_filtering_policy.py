from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .policy import Policy
    from .web_filtering_policy_settings import WebFilteringPolicySettings

from .policy import Policy

@dataclass
class WebFilteringPolicy(Policy, Parsable):
    # The OdataType property
    odata_type: Optional[str] = "#microsoft.graph.networkaccess.webFilteringPolicy"
    # The date and time when the web filtering policy was last modified. Read-only.
    last_modified_date_time: Optional[datetime.datetime] = None
    # The settings property
    settings: Optional[WebFilteringPolicySettings] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WebFilteringPolicy:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WebFilteringPolicy
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WebFilteringPolicy()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .policy import Policy
        from .web_filtering_policy_settings import WebFilteringPolicySettings

        from .policy import Policy
        from .web_filtering_policy_settings import WebFilteringPolicySettings

        fields: dict[str, Callable[[Any], None]] = {
            "lastModifiedDateTime": lambda n : setattr(self, 'last_modified_date_time', n.get_datetime_value()),
            "settings": lambda n : setattr(self, 'settings', n.get_object_value(WebFilteringPolicySettings)),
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
        writer.write_datetime_value("lastModifiedDateTime", self.last_modified_date_time)
        writer.write_object_value("settings", self.settings)
    

