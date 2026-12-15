from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .classification_grading_job_response import ClassificationGradingJobResponse
    from .detected_sensitive_content_wrapper import DetectedSensitiveContentWrapper
    from .job_response_base import JobResponseBase

from .job_response_base import JobResponseBase

@dataclass
class ClassificationJobResponse(JobResponseBase, Parsable):
    # The OdataType property
    odata_type: Optional[str] = None
    # The result property
    result: Optional[DetectedSensitiveContentWrapper] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ClassificationJobResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ClassificationJobResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        try:
            child_node = parse_node.get_child_node("@odata.type")
            mapping_value = child_node.get_str_value() if child_node else None
        except AttributeError:
            mapping_value = None
        if not mapping_value:
            return ClassificationJobResponse()
        if mapping_value.casefold() == "#microsoft.graph.classificationGradingJobResponse".casefold():
            from .classification_grading_job_response import ClassificationGradingJobResponse

            return ClassificationGradingJobResponse()
        return ClassificationJobResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .classification_grading_job_response import ClassificationGradingJobResponse
        from .detected_sensitive_content_wrapper import DetectedSensitiveContentWrapper
        from .job_response_base import JobResponseBase

        from .classification_grading_job_response import ClassificationGradingJobResponse
        from .detected_sensitive_content_wrapper import DetectedSensitiveContentWrapper
        from .job_response_base import JobResponseBase

        fields: dict[str, Callable[[Any], None]] = {
            "result": lambda n : setattr(self, 'result', n.get_object_value(DetectedSensitiveContentWrapper)),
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
        writer.write_object_value("result", self.result)
    

