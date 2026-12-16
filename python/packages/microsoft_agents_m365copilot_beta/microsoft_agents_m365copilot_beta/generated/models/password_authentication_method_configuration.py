from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .authentication_method_configuration import AuthenticationMethodConfiguration

from .authentication_method_configuration import AuthenticationMethodConfiguration

@dataclass
class PasswordAuthenticationMethodConfiguration(AuthenticationMethodConfiguration, Parsable):
    # The OdataType property
    odata_type: Optional[str] = "#microsoft.graph.passwordAuthenticationMethodConfiguration"
    # Whether users who are registered only for passwordless authentication methods can change their password through the My Sign-ins portal. The default value is false. Not nullable. Applies tenant-wide, without group-level or password-profile-level targeting. Supported in workforce tenants only.
    allow_password_change_after_secure_sign_in: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PasswordAuthenticationMethodConfiguration:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PasswordAuthenticationMethodConfiguration
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PasswordAuthenticationMethodConfiguration()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .authentication_method_configuration import AuthenticationMethodConfiguration

        from .authentication_method_configuration import AuthenticationMethodConfiguration

        fields: dict[str, Callable[[Any], None]] = {
            "allowPasswordChangeAfterSecureSignIn": lambda n : setattr(self, 'allow_password_change_after_secure_sign_in', n.get_bool_value()),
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
        writer.write_bool_value("allowPasswordChangeAfterSecureSignIn", self.allow_password_change_after_secure_sign_in)
    

