"""Constants for the Midea Smart Home integration.

This module contains all constant definitions used across the integration,
including configuration keys, device types, paths, and embedded Lua scripts.
"""

DOMAIN = "midea_smart_home"

JSON_FILES_PATH = f".storage/{DOMAIN}/json_files"
LUA_DEVICE_PATH = f".storage/{DOMAIN}/lua_devices"
LUA_COMMON_PATH = f".storage/{DOMAIN}/lua_common"
PLUGIN_DEVICE_PATH = f".storage/{DOMAIN}/plugin_devices"
LUA_CUSTOM_PATH = "lua"

CONF_ACCOUNT = "account"
CONF_PASSWORD = "password"
CONF_DEVICE_ID = "device_id"
CONF_TOKEN = "token"
CONF_KEY = "key"
CONF_LUA_FILE = "lua_file"
CONF_DEVICE_TYPE = "device_type"
CONF_IP = "ip"
CONF_PORT = "port"
CONF_SN = "sn"
CONF_SN8 = "sn8"
CONF_UDPID = "udpid"
CONF_PRODUCT_MODEL = "product_model"
CONF_MODEL_NUMBER = "model_number"
CONF_MANUFACTURER_CODE = "manufacturer_code"
CONF_BRAND = "brand"
CONF_DEVICE_NAME = "device_name"
CONF_HOME_NAME = "home_name"
CONF_ROOM_NAME = "room_name"
CONF_PROTOCOL = "protocol"
CONF_CATEGORY = "category"
CONF_UPDATE_CHECK_INTERVAL = "update_check_interval"
CONF_CLOUD_STATS_INTERVAL = "cloud_stats_interval"
CONF_CONNECTION_TYPE = "connection_type"

# Optional YAML discovery settings. Defaults preserve the original unicast
# burst behavior; a non-zero send interval spaces per-IP probes apart.
CONF_DISCOVERY = "discovery"
CONF_UNICAST_SEND_INTERVAL = "unicast_send_interval"
CONF_UNICAST_SCAN_TIMEOUT = "unicast_scan_timeout"
DEFAULT_UNICAST_SEND_INTERVAL = 0.0
DEFAULT_UNICAST_SCAN_TIMEOUT = 5.0
DISCOVERY_OPTIONS_KEY = "discovery_options"

# Connection type per device: how it is reached at runtime.
# cloud_v2: Midea ODM cloud (Thing Model V2 properties, ref: midea_odm_device)
# lan: local TCP communication (existing behavior)
# cloud_v1: Meiju cloud Lua status query (ref: midea_auto_cloud)
CONNECTION_TYPE_CLOUD_V2 = "cloud_v2"
CONNECTION_TYPE_LAN = "lan"
CONNECTION_TYPE_CLOUD_V1 = "cloud_v1"

# Icon + letter badges identifying the connection type of a device,
# shown in the add-device list and next to the model in device info.
CONNECTION_TYPE_BADGES = {
    CONNECTION_TYPE_CLOUD_V2: "☁️Cloud V2",
    CONNECTION_TYPE_LAN: "🖥️Lan",
    CONNECTION_TYPE_CLOUD_V1: "☁️Cloud V1",
}

# Default polling interval (seconds) for cloud-connected devices.
DEFAULT_CLOUD_SCAN_INTERVAL = 30

# Fallback brand key when the cloud returns an empty brand value.
DEFAULT_BRAND = "midea"

# Chinese cloud brand values mapped to their translation key; English values
# are slugified directly (e.g. "Little Swan" -> little_swan).
BRAND_SLUGS = {
    "美的": "midea",
    "小天鹅": "little_swan",
    "森森": "sensen",
    "青萍": "qingping",
    "科慕": "colmo",
    "东芝": "toshiba",
    "华凌": "wahin",
    "布谷": "bugu"
}

# Default polling interval (seconds) for cloud statistics sensors (6 hours).
DEFAULT_CLOUD_STATS_SCAN_INTERVAL = 6 * 60 * 60

# Setup mode: "auto" (account login + LAN discovery) or "manual" (no cloud)
SETUP_MODE_AUTO = "auto"
SETUP_MODE_MANUAL = "manual"

DEFAULT_PORT = 6444

UPDATE_CHECK_OFF = "off"
UPDATE_CHECK_12H = "12"
UPDATE_CHECK_24H = "24"
UPDATE_CHECK_DEFAULT = UPDATE_CHECK_24H

# Cloud statistics polling interval options, stored as hour strings.
CLOUD_STATS_INTERVAL_1H = "1"
CLOUD_STATS_INTERVAL_3H = "3"
CLOUD_STATS_INTERVAL_6H = "6"
CLOUD_STATS_INTERVAL_12H = "12"
CLOUD_STATS_INTERVAL_24H = "24"
CLOUD_STATS_INTERVAL_DISABLED = "0"
CLOUD_STATS_INTERVAL_DEFAULT = CLOUD_STATS_INTERVAL_6H


class ProtocolVersion:
    V1 = 1
    V2 = 2
    V3 = 3

DEVICE_TYPES = {
    0x13: "Smart Light / Fan Light",
    0x14: "Electric Curtain",
    0x17: "Laundry Machine",
    0x26: "Bath Heater",
    0x40: "Cooling Fan",
    0x58: "Smart Fish Tank",
    0x9B: "Steam Oven",
    0x9C: "Integrated Stove",
    0xA1: "Dehumidifier",
    0xAC: "Floor Air Conditioner / Wall Air Conditioner / Central Air Conditioner / Central Fresh Air / Central Miniaturized Fresh Air",
    0xAD: "Air Sensor",
    0xB0: "Microwave Oven",
    0xB3: "Disinfection Cabinet",
    0xB6: "Range Hood",
    0xB8: "Smart Robot Vacuum",
    0xBC: "Air Detector",
    0xBF: "Microwave Steam Oven",
    0xC2: "Smart Toilet",
    0xCA: "Multi-Door Fridge",
    0xCC: "WiFi Remote Control Device (Central Air Conditioner)",
    0xCD: "Air Source Heat Pump Water Heater",
    0xCE: "Fresh Air Appliance",
    0xCF: "Multi-zone Heating Controller",
    0xD9: "Twin Tub Washing Machine (Left & Right / Top & Bottom)",
    0xDA: "Top Load Washing Machine",
    0xDB: "Cylinder Washing Machine",
    0xDC: "Clothes Dryer",
    0xE1: "Dishwasher",
    0xE2: "Electric Water Heater",
    0xE3: "Gas Water Heater",
    0xE6: "Gas Wall Hanging Stove",
    0xEA: "Rice Cooker",
    0xEC: "Electric Pressure Cooker",
    0xED: "Net Drinking Machine / Water Purifier / Pipeline Machine / Water Softener / Pre-filter​",
    0xF1: "Blender",
    0xFA: "Electric Fan",
    0xFB: "Electric Heater",
    0xFC: "Air Purifier",
    0xFD: "Humidifier"
}

PLATFORMS = ["binary_sensor", "button", "climate", "cover", "fan", "humidifier", "light", "lock", "number", "select", "sensor", "switch", "text", "time", "update", "vacuum", "water_heater"]
