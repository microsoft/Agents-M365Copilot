from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .sensitive_content_location import SensitiveContentLocation

from .sensitive_content_location import SensitiveContentLocation

@dataclass
class ClassificationGradingContentLocation(SensitiveContentLocation, Parsable):
    # The complete match and surrounding text, clipped to document boundaries. The default context is up to 100 characters on each side. Read-only, nullable, and omitted when unavailable.
    context_text: Optional[str] = None
    # The OdataType property
    odata_type: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ClassificationGradingContentLocation:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ClassificationGradingContentLocation
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ClassificationGradingContentLocation()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .sensitive_content_location import SensitiveContentLocation

        from .sensitive_content_location import SensitiveContentLocation

        fields: dict[str, Callable[[Any], None]] = {
            "contextText": lambda n : setattr(self, 'context_text', n.get_str_value()),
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
        writer.write_str_value("contextText", self.context_text)
    

