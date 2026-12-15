from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .risk_analysis_violation import RiskAnalysisViolation

@dataclass
class RiskAnalysisResult(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The URL of the risk analysis report in the originating system. Read-only. Nullable.
    external_reference_url: Optional[str] = None
    # The OdataType property
    odata_type: Optional[str] = None
    # Violations reported by the risk analysis provider. An empty collection alone doesn't establish that an assignment is free of conflicts. Read-only. Not nullable.
    violations: Optional[list[RiskAnalysisViolation]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> RiskAnalysisResult:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: RiskAnalysisResult
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return RiskAnalysisResult()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .risk_analysis_violation import RiskAnalysisViolation

        from .risk_analysis_violation import RiskAnalysisViolation

        fields: dict[str, Callable[[Any], None]] = {
            "externalReferenceUrl": lambda n : setattr(self, 'external_reference_url', n.get_str_value()),
            "@odata.type": lambda n : setattr(self, 'odata_type', n.get_str_value()),
            "violations": lambda n : setattr(self, 'violations', n.get_collection_of_object_values(RiskAnalysisViolation)),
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
        writer.write_str_value("externalReferenceUrl", self.external_reference_url)
        writer.write_str_value("@odata.type", self.odata_type)
        writer.write_collection_of_object_values("violations", self.violations)
        writer.write_additional_data_value(self.additional_data)
    

