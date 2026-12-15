from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .http_request_method import HttpRequestMethod
    from .web_filtering_destination_target import WebFilteringDestinationTarget

@dataclass
class WebFilteringDestinationMatching(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The HTTP request method to match. This flagged enumeration allows multiple members to be selected simultaneously. The possible values are: get, post, patch, put, delete, unknownFutureValue.
    http_request_method: Optional[HttpRequestMethod] = None
    # The OdataType property
    odata_type: Optional[str] = None
    # The URL or web category destinations to match.
    targets: Optional[list[WebFilteringDestinationTarget]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WebFilteringDestinationMatching:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WebFilteringDestinationMatching
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WebFilteringDestinationMatching()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .http_request_method import HttpRequestMethod
        from .web_filtering_destination_target import WebFilteringDestinationTarget

        from .http_request_method import HttpRequestMethod
        from .web_filtering_destination_target import WebFilteringDestinationTarget

        fields: dict[str, Callable[[Any], None]] = {
            "httpRequestMethod": lambda n : setattr(self, 'http_request_method', n.get_collection_of_enum_values(HttpRequestMethod)),
            "@odata.type": lambda n : setattr(self, 'odata_type', n.get_str_value()),
            "targets": lambda n : setattr(self, 'targets', n.get_collection_of_object_values(WebFilteringDestinationTarget)),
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
        writer.write_enum_value("httpRequestMethod", self.http_request_method)
        writer.write_str_value("@odata.type", self.odata_type)
        writer.write_collection_of_object_values("targets", self.targets)
        writer.write_additional_data_value(self.additional_data)
    

