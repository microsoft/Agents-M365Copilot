from enum import Enum

class AndroidDeviceOwnerWiFiSecurityType(str, Enum):
    # Open (No Authentication).
    Open = "open",
    # WEP Encryption.
    Wep = "wep",
    # WPA-Personal/WPA2-Personal.
    WpaPersonal = "wpaPersonal",
    # WPA-Enterprise/WPA2-Enterprise. Must use AndroidDeviceOwnerEnterpriseWifiConfiguration type to configure enterprise options.
    WpaEnterprise = "wpaEnterprise",
    # Indicates the Wi-Fi Security Type is set to WPA3-Enterprise 192-bit mode. Must use AndroidDeviceOwnerEnterpriseWifiConfiguration type to configure enterprise options.
    Wpa3Enterprise192Bit = "wpa3Enterprise192Bit",

