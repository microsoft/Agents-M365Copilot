from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from ..entity import Entity
    from .hunting_function_type import HuntingFunctionType
    from .hunting_schema_function_parameter import HuntingSchemaFunctionParameter
    from .hunting_schema_table_column import HuntingSchemaTableColumn

from ..entity import Entity

@dataclass
class HuntingSavedFunction(Entity, Parsable):
    # The body property
    body: Optional[str] = None
    # The createdBy property
    created_by: Optional[str] = None
    # The description property
    description: Optional[str] = None
    # The functionType property
    function_type: Optional[HuntingFunctionType] = None
    # The inputParameters property
    input_parameters: Optional[list[HuntingSchemaFunctionParameter]] = None
    # The isReadOnly property
    is_read_only: Optional[bool] = None
    # The isShared property
    is_shared: Optional[bool] = None
    # The lastModifiedBy property
    last_modified_by: Optional[str] = None
    # The lastModifiedDateTime property
    last_modified_date_time: Optional[datetime.datetime] = None
    # The name property
    name: Optional[str] = None
    # The OdataType property
    odata_type: Optional[str] = None
    # The outputColumns property
    output_columns: Optional[list[HuntingSchemaTableColumn]] = None
    # The path property
    path: Optional[str] = None
    # The resourceId property
    resource_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> HuntingSavedFunction:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: HuntingSavedFunction
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return HuntingSavedFunction()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from ..entity import Entity
        from .hunting_function_type import HuntingFunctionType
        from .hunting_schema_function_parameter import HuntingSchemaFunctionParameter
        from .hunting_schema_table_column import HuntingSchemaTableColumn

        from ..entity import Entity
        from .hunting_function_type import HuntingFunctionType
        from .hunting_schema_function_parameter import HuntingSchemaFunctionParameter
        from .hunting_schema_table_column import HuntingSchemaTableColumn

        fields: dict[str, Callable[[Any], None]] = {
            "body": lambda n : setattr(self, 'body', n.get_str_value()),
            "createdBy": lambda n : setattr(self, 'created_by', n.get_str_value()),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "functionType": lambda n : setattr(self, 'function_type', n.get_enum_value(HuntingFunctionType)),
            "inputParameters": lambda n : setattr(self, 'input_parameters', n.get_collection_of_object_values(HuntingSchemaFunctionParameter)),
            "isReadOnly": lambda n : setattr(self, 'is_read_only', n.get_bool_value()),
            "isShared": lambda n : setattr(self, 'is_shared', n.get_bool_value()),
            "lastModifiedBy": lambda n : setattr(self, 'last_modified_by', n.get_str_value()),
            "lastModifiedDateTime": lambda n : setattr(self, 'last_modified_date_time', n.get_datetime_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "outputColumns": lambda n : setattr(self, 'output_columns', n.get_collection_of_object_values(HuntingSchemaTableColumn)),
            "path": lambda n : setattr(self, 'path', n.get_str_value()),
            "resourceId": lambda n : setattr(self, 'resource_id', n.get_str_value()),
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
        writer.write_str_value("body", self.body)
        writer.write_str_value("description", self.description)
        writer.write_enum_value("functionType", self.function_type)
        writer.write_collection_of_object_values("inputParameters", self.input_parameters)
        writer.write_bool_value("isShared", self.is_shared)
        writer.write_str_value("name", self.name)
        writer.write_str_value("path", self.path)
    

