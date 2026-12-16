from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .e_sim_discovery_state import ESimDiscoveryState
    from .e_sim_profile_error_detail import ESimProfileErrorDetail
    from .e_sim_profile_state import ESimProfileState

@dataclass
class ESimProfile(AdditionalDataHolder, Parsable):
    """
    Represents an eSIM profile installed on a managed device.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Indicates whether the discovered profile must be enabled automatically after install. Windows only. This property is read-only.
    auto_enable: Optional[bool] = None
    # The version of the carrier settings. This value is available in iOS 12 and later. Apple only. This property is read-only.
    carrier_settings_version: Optional[str] = None
    # The identifier of the entity (user or policy) that configured the eSIM profile. This property is read-only.
    configured_by: Optional[str] = None
    # Current state of the discovery operation for an eSIM download server.
    discovery_state: Optional[ESimDiscoveryState] = None
    # Indicates the detailed error condition for an eSIM profile operation.
    download_error_detail: Optional[ESimProfileErrorDetail] = None
    # The name of the download server (SM-DP+ / discovery server). Windows only. This property is read-only.
    download_server_name: Optional[str] = None
    # The eUICC Identifier (EID) of the eSIM card. This property is read-only.
    eid: Optional[str] = None
    # The composite inventory entity identifier for this eSIM profile instance. This property is read-only.
    entity_id: Optional[str] = None
    # Indicates the detailed error condition for an eSIM profile operation.
    error_detail: Optional[ESimProfileErrorDetail] = None
    # The Integrated Circuit Card Identifier (ICCID) of the eSIM profile. This property is read-only.
    iccid: Optional[str] = None
    # The device International Mobile Equipment Identity (IMEI) number. This value is available in iOS 12 and later. Apple only. This property is read-only.
    imei: Optional[str] = None
    # Indicates whether the eSIM profile is the currently active profile on the device. This property is read-only.
    is_active: Optional[bool] = None
    # Indicates whether the server is a discovery server or if it is used for bulk download. Windows only. This property is read-only.
    is_discovery_server: Optional[bool] = None
    # Indicates whether the eSIM profile is currently enabled. This property is read-only.
    is_enabled: Optional[bool] = None
    # The label of this subscription. This value is available in iOS 12 and later. Apple only. This property is read-only.
    label: Optional[str] = None
    # The unique identifier for this subscription. This value is available in iOS 12 and later. Apple only. This property is read-only.
    label_id: Optional[str] = None
    # The matching identifier used to download the eSIM profile. This property is read-only.
    matching_id: Optional[str] = None
    # How many times profile download should be attempted before giving up. Windows only. This property is read-only.
    maximum_attempts: Optional[int] = None
    # The device Mobile Equipment Identifier (MEID) number. This value is available in iOS 12 and later. Apple only. This property is read-only.
    meid: Optional[str] = None
    # The OdataType property
    odata_type: Optional[str] = None
    # The raw phone number without punctuation and including country code. This value is available in iOS 12 and later. Apple only. This property is read-only.
    phone_number: Optional[str] = None
    # The name of the SM-DP+ server for the eSIM profile. This property is read-only.
    server_name: Optional[str] = None
    # The description of the slot that contains the SIM representing this subscription. This value is available in iOS 12 and later. Apple only. This property is read-only.
    slot: Optional[str] = None
    # Indicates the state of an eSIM profile on a managed device.
    state: Optional[ESimProfileState] = None
    # The name of the home carrier network. This value is available in iOS 16 and later. Apple only. This property is read-only.
    subscriber_carrier_network: Optional[str] = None
    # The Windows eSIM identifier used as part of the composite inventory entity identifier. This property is read-only.
    windows_e_sim_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ESimProfile:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ESimProfile
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ESimProfile()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .e_sim_discovery_state import ESimDiscoveryState
        from .e_sim_profile_error_detail import ESimProfileErrorDetail
        from .e_sim_profile_state import ESimProfileState

        from .e_sim_discovery_state import ESimDiscoveryState
        from .e_sim_profile_error_detail import ESimProfileErrorDetail
        from .e_sim_profile_state import ESimProfileState

        fields: dict[str, Callable[[Any], None]] = {
            "autoEnable": lambda n : setattr(self, 'auto_enable', n.get_bool_value()),
            "carrierSettingsVersion": lambda n : setattr(self, 'carrier_settings_version', n.get_str_value()),
            "configuredBy": lambda n : setattr(self, 'configured_by', n.get_str_value()),
            "discoveryState": lambda n : setattr(self, 'discovery_state', n.get_enum_value(ESimDiscoveryState)),
            "downloadErrorDetail": lambda n : setattr(self, 'download_error_detail', n.get_enum_value(ESimProfileErrorDetail)),
            "downloadServerName": lambda n : setattr(self, 'download_server_name', n.get_str_value()),
            "eid": lambda n : setattr(self, 'eid', n.get_str_value()),
            "entityId": lambda n : setattr(self, 'entity_id', n.get_str_value()),
            "errorDetail": lambda n : setattr(self, 'error_detail', n.get_enum_value(ESimProfileErrorDetail)),
            "iccid": lambda n : setattr(self, 'iccid', n.get_str_value()),
            "imei": lambda n : setattr(self, 'imei', n.get_str_value()),
            "isActive": lambda n : setattr(self, 'is_active', n.get_bool_value()),
            "isDiscoveryServer": lambda n : setattr(self, 'is_discovery_server', n.get_bool_value()),
            "isEnabled": lambda n : setattr(self, 'is_enabled', n.get_bool_value()),
            "label": lambda n : setattr(self, 'label', n.get_str_value()),
            "labelId": lambda n : setattr(self, 'label_id', n.get_str_value()),
            "matchingId": lambda n : setattr(self, 'matching_id', n.get_str_value()),
            "maximumAttempts": lambda n : setattr(self, 'maximum_attempts', n.get_int_value()),
            "meid": lambda n : setattr(self, 'meid', n.get_str_value()),
            "@odata.type": lambda n : setattr(self, 'odata_type', n.get_str_value()),
            "phoneNumber": lambda n : setattr(self, 'phone_number', n.get_str_value()),
            "serverName": lambda n : setattr(self, 'server_name', n.get_str_value()),
            "slot": lambda n : setattr(self, 'slot', n.get_str_value()),
            "state": lambda n : setattr(self, 'state', n.get_enum_value(ESimProfileState)),
            "subscriberCarrierNetwork": lambda n : setattr(self, 'subscriber_carrier_network', n.get_str_value()),
            "windowsESimId": lambda n : setattr(self, 'windows_e_sim_id', n.get_str_value()),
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
        writer.write_bool_value("autoEnable", self.auto_enable)
        writer.write_str_value("carrierSettingsVersion", self.carrier_settings_version)
        writer.write_str_value("configuredBy", self.configured_by)
        writer.write_enum_value("discoveryState", self.discovery_state)
        writer.write_enum_value("downloadErrorDetail", self.download_error_detail)
        writer.write_str_value("downloadServerName", self.download_server_name)
        writer.write_str_value("eid", self.eid)
        writer.write_enum_value("errorDetail", self.error_detail)
        writer.write_str_value("iccid", self.iccid)
        writer.write_str_value("imei", self.imei)
        writer.write_bool_value("isActive", self.is_active)
        writer.write_bool_value("isDiscoveryServer", self.is_discovery_server)
        writer.write_bool_value("isEnabled", self.is_enabled)
        writer.write_str_value("label", self.label)
        writer.write_str_value("labelId", self.label_id)
        writer.write_str_value("matchingId", self.matching_id)
        writer.write_int_value("maximumAttempts", self.maximum_attempts)
        writer.write_str_value("meid", self.meid)
        writer.write_str_value("@odata.type", self.odata_type)
        writer.write_str_value("phoneNumber", self.phone_number)
        writer.write_str_value("serverName", self.server_name)
        writer.write_str_value("slot", self.slot)
        writer.write_enum_value("state", self.state)
        writer.write_str_value("subscriberCarrierNetwork", self.subscriber_carrier_network)
        writer.write_additional_data_value(self.additional_data)
    

