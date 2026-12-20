import asyncio
import json
import logging
import socket
from pathlib import Path
from typing import Any

import lupa.lua51
import voluptuous as vol
from aiohttp import ClientSession
from homeassistant import config_entries
from homeassistant.core import callback
from homeassistant.data_entry_flow import FlowResult
import homeassistant.helpers.config_validation as cv
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.selector import SelectSelector, SelectSelectorConfig, SelectSelectorMode, TextSelector, TextSelectorConfig, TextSelectorType

from .const import (
    CONF_ACCOUNT,
    CONF_BRAND,
    CONF_CATEGORY,
    CONF_CONNECTION_TYPE,
    CONF_DEVICE_ID,
    CONF_DEVICE_NAME,
    CONF_DEVICE_TYPE,
    CONF_HOME_NAME,
    CONF_IP,
    CONF_KEY,
    CONF_LUA_FILE,
    CONF_MANUFACTURER_CODE,
    CONF_PASSWORD,
    CONF_PORT,
    CONF_PROTOCOL,
    CONF_ROOM_NAME,
    CONF_SN,
    CONF_SN8,
    CONF_UDPID,
    CONF_PRODUCT_MODEL,
    CONF_MODEL_NUMBER,
    CONF_TOKEN,
    CONF_UNICAST_SCAN_TIMEOUT,
    CONF_UNICAST_SEND_INTERVAL,
    CONNECTION_TYPE_BADGES,
    CONNECTION_TYPE_CLOUD_V1,
    CONNECTION_TYPE_CLOUD_V2,
    CONNECTION_TYPE_LAN,
    DEFAULT_CLOUD_SCAN_INTERVAL,
    DEFAULT_PORT,
    DEFAULT_UNICAST_SCAN_TIMEOUT,
    DEFAULT_UNICAST_SEND_INTERVAL,
    DEVICE_TYPES,
    DISCOVERY_OPTIONS_KEY,
    DOMAIN,
    JSON_FILES_PATH,
    LUA_COMMON_PATH,
    LUA_CUSTOM_PATH,
    LUA_DEVICE_PATH,
    ProtocolVersion,
    SETUP_MODE_AUTO,
    SETUP_MODE_MANUAL,
)
from .device_mapping import get_device_mapping
from .device_mapping.cloud_v2 import has_cloud_v2_mapping
from .midea_lib.packet_builder import PacketBuilder
from .midea_lib.discovery import discover_devices, DISCOVERY_TIMEOUT
from .midea_lib.lua import write_file, decrypt_lua_code, ensure_lua_files
from .midea_lib.setup import validate_device
from .midea_lib.cloud import download_lua_file, ensure_plugin_file
from .midea_lib.cloud_runtime import build_query_params
from .midea_lib.exceptions import CloudLoginError, MideaError

from .midea_lib.logger import prefix_logger

_LOGGER = logging.getLogger(__name__)
_LOGGER = prefix_logger(_LOGGER, "[config_flow]")

STEP_AUTO_ADD_SCHEMA = vol.Schema({
    vol.Required(CONF_ACCOUNT): str,
    vol.Required(CONF_PASSWORD): str,
    vol.Optional("scan_address", default="auto"): str,
    vol.Optional("scan_mode", default="broadcast"): SelectSelector(
        SelectSelectorConfig(
            options=["broadcast", "unicast"],
            translation_key="scan_mode",
            mode=SelectSelectorMode.DROPDOWN,
        )
    )
})

_PROTOCOL_SELECTOR = SelectSelector(
    SelectSelectorConfig(
        options=[
            {"value": str(ProtocolVersion.V1), "label": "V1"},
            {"value": str(ProtocolVersion.V2), "label": "V2"},
            {"value": str(ProtocolVersion.V3), "label": "V3"},
        ],
        mode=SelectSelectorMode.DROPDOWN,
    )
)

def _build_manual_device_schema(
    device_id: str = "",
    ip_address: str = "",
    device_type: str = "",
    protocol: str = str(ProtocolVersion.V3),
    device_name: str = "",
    sn: str = "",
    sn8: str = "",
    token: str = "",
    key: str = "",
    lua_file: str = "",
) -> vol.Schema:
    """Build the manual device entry form schema (no cloud login required)."""
    return vol.Schema({
        vol.Required(
            CONF_DEVICE_ID,
            description={"suggested_value": device_id},
        ): str,
        vol.Required(
            CONF_IP,
            description={"suggested_value": ip_address},
        ): str,
        vol.Optional(
            CONF_PORT,
            default=DEFAULT_PORT,
            description={"suggested_value": DEFAULT_PORT},
        ): int,
        vol.Required(
            CONF_DEVICE_TYPE,
            description={"suggested_value": device_type},
        ): str,
        vol.Required(
            CONF_PROTOCOL,
            default=protocol,
        ): _PROTOCOL_SELECTOR,
        vol.Optional(
            CONF_DEVICE_NAME,
            description={"suggested_value": device_name},
        ): str,
        vol.Optional(
            CONF_SN,
            description={"suggested_value": sn},
        ): str,
        vol.Optional(
            CONF_SN8,
            description={"suggested_value": sn8},
        ): str,
        vol.Optional(
            CONF_TOKEN,
            description={"suggested_value": token},
        ): str,
        vol.Optional(
            CONF_KEY,
            description={"suggested_value": key},
        ): str,
        vol.Required(
            CONF_LUA_FILE,
            description={"suggested_value": lua_file},
        ): str,
    })

def _parse_manual_device_input(user_input: dict) -> tuple[dict | None, str]:
    """Parse and normalize manual device input.

    Returns (device_info, error) where device_info contains normalized
    int/str values, or (None, error_key) on invalid input.
    """
    device_id_raw = str(user_input.get(CONF_DEVICE_ID, "")).strip()
    if not device_id_raw.isdigit():
        return None, "invalid_device_id"
    device_id = int(device_id_raw)

    ip_address = str(user_input.get(CONF_IP, "")).strip()
    if not ip_address:
        return None, "invalid_ip"

    device_type_raw = str(user_input.get(CONF_DEVICE_TYPE, "")).strip()
    try:
        device_type = int(device_type_raw, 16)
    except ValueError:
        return None, "invalid_device_type"

    protocol_raw = str(user_input.get(CONF_PROTOCOL, str(ProtocolVersion.V3)))
    try:
        protocol = int(protocol_raw)
    except ValueError:
        return None, "invalid_protocol"
    if protocol not in (ProtocolVersion.V1, ProtocolVersion.V2, ProtocolVersion.V3):
        return None, "invalid_protocol"

    is_v3 = protocol == ProtocolVersion.V3
    token = str(user_input.get(CONF_TOKEN, "") or "").strip()
    key = str(user_input.get(CONF_KEY, "") or "").strip()
    if is_v3 and (not token or not key):
        return None, "missing_token_key"

    lua_file = str(user_input.get(CONF_LUA_FILE, "") or "").strip()
    if not lua_file:
        return None, "missing_lua_file"

    try:
        port = int(user_input.get(CONF_PORT, DEFAULT_PORT))
    except (TypeError, ValueError):
        port = DEFAULT_PORT

    info = {
        CONF_DEVICE_ID: device_id,
        CONF_IP: ip_address,
        CONF_PORT: port,
        CONF_DEVICE_TYPE: device_type,
        CONF_PROTOCOL: protocol,
        CONF_DEVICE_NAME: str(user_input.get(CONF_DEVICE_NAME, "") or "").strip(),
        CONF_SN: str(user_input.get(CONF_SN, "") or "").strip(),
        CONF_SN8: str(user_input.get(CONF_SN8, "") or "").strip(),
        CONF_TOKEN: token if is_v3 else "",
        CONF_KEY: key if is_v3 else "",
        CONF_LUA_FILE: lua_file,
    }
    return info, ""

_SCAN_FORM_SCHEMA = vol.Schema({
    vol.Optional("scan_address", default="auto"): str,
    vol.Optional("scan_mode", default="broadcast"): SelectSelector(
        SelectSelectorConfig(
            options=["broadcast", "unicast"],
            translation_key="scan_mode",
            mode=SelectSelectorMode.DROPDOWN,
        )
    )
})

def _build_manual_device_selector_options(discovered: dict) -> dict[str, str]:
    """Build the device options map for the manual-mode multi-select form."""
    return {str(did): _device_label({}, info) for did, info in discovered.items()}

def _get_configured_device_ids(hass) -> set:
    """Collect device IDs already present in ANY config entry of this domain."""
    ids: set = set()
    for entry in hass.config_entries.async_entries(DOMAIN):
        for device in entry.data.get("devices", []):
            ids.add(device.get(CONF_DEVICE_ID))
    return ids

async def _async_discover_devices(hass, scan_address: str, scan_mode: str) -> dict:
    """Run local discovery with optional YAML timing overrides."""
    options = (hass.data.get(DOMAIN) or {}).get(DISCOVERY_OPTIONS_KEY) or {}
    try:
        send_interval = float(
            options.get(CONF_UNICAST_SEND_INTERVAL, DEFAULT_UNICAST_SEND_INTERVAL)
        )
        scan_timeout = float(
            options.get(CONF_UNICAST_SCAN_TIMEOUT, DEFAULT_UNICAST_SCAN_TIMEOUT)
        )
    except (TypeError, ValueError):
        send_interval = DEFAULT_UNICAST_SEND_INTERVAL
        scan_timeout = DEFAULT_UNICAST_SCAN_TIMEOUT
    return await hass.async_add_executor_job(
        discover_devices,
        DISCOVERY_TIMEOUT,
        scan_address,
        scan_mode,
        send_interval,
        scan_timeout,
    )

async def _process_manual_device(flow, user_input: dict) -> dict | None:
    """Validate a manual device form submission and store it on success.

    Appends/updates the device in flow._devices_data and saves the JSON cache.
    Returns None on success, or an errors dict to show on the form.
    """
    info, error = _parse_manual_device_input(user_input)
    if info is None:
        return {"base": error}

    lua_common_dir = get_lua_common_path(flow.hass.config.config_dir)
    await flow._download_common_lua_files(lua_common_dir)

    valid, error_msg = await validate_device(
        flow.hass,
        info[CONF_DEVICE_ID],
        info[CONF_IP],
        info[CONF_PORT],
        info[CONF_TOKEN],
        info[CONF_KEY],
        info[CONF_LUA_FILE],
        info[CONF_PROTOCOL],
        sn=info[CONF_SN],
        sn8=info[CONF_SN8],
        device_type=info[CONF_DEVICE_TYPE],
    )
    if not valid:
        return {"base": error_msg or "cannot_connect"}

    device_data = {
        CONF_DEVICE_ID: info[CONF_DEVICE_ID],
        CONF_IP: info[CONF_IP],
        CONF_PORT: info[CONF_PORT],
        CONF_DEVICE_TYPE: hex(info[CONF_DEVICE_TYPE]),
        CONF_SN: info[CONF_SN],
        CONF_SN8: info[CONF_SN8],
        CONF_PRODUCT_MODEL: "",
        CONF_MODEL_NUMBER: "",
        CONF_DEVICE_NAME: info[CONF_DEVICE_NAME],
        CONF_MANUFACTURER_CODE: info[CONF_SN][:4] or "0000",
        CONF_CATEGORY: "",
        CONF_BRAND: "",
        CONF_TOKEN: info[CONF_TOKEN],
        CONF_KEY: info[CONF_KEY],
        CONF_LUA_FILE: info[CONF_LUA_FILE],
        CONF_PROTOCOL: info[CONF_PROTOCOL],
        CONF_HOME_NAME: "",
        CONF_ROOM_NAME: "",
        CONF_CONNECTION_TYPE: CONNECTION_TYPE_LAN,
    }

    existing_index = next(
        (i for i, d in enumerate(flow._devices_data)
         if d.get(CONF_DEVICE_ID) == info[CONF_DEVICE_ID]),
        None
    )
    if existing_index is not None:
        flow._devices_data[existing_index] = device_data
    else:
        flow._devices_data.append(device_data)

    await flow.hass.async_add_executor_job(flow._save_device_to_json, device_data)
    return None

def _apply_manual_user_input(prefill: dict, user_input: dict) -> None:
    """Keep user-entered values on the form after a validation error."""
    prefill.update({
        "device_id": str(user_input.get(CONF_DEVICE_ID, "") or ""),
        "ip_address": str(user_input.get(CONF_IP, "") or ""),
        "device_type": str(user_input.get(CONF_DEVICE_TYPE, "") or ""),
        "protocol": str(user_input.get(CONF_PROTOCOL, ProtocolVersion.V3)),
        "device_name": str(user_input.get(CONF_DEVICE_NAME, "") or ""),
        "sn": str(user_input.get(CONF_SN, "") or ""),
        "sn8": str(user_input.get(CONF_SN8, "") or ""),
        "token": str(user_input.get(CONF_TOKEN, "") or ""),
        "key": str(user_input.get(CONF_KEY, "") or ""),
        "lua_file": str(user_input.get(CONF_LUA_FILE, "") or ""),
    })

async def _manual_device_prefill(flow, info: dict) -> dict:
    """Build suggested values for the manual device form.

    Fills everything known from LAN discovery (device id, IP, type, protocol,
    SN/SN8); additionally prefills token/key from the local JSON cache and
    the Lua file path if the file already exists on disk.
    """
    device_type = info.get(CONF_DEVICE_TYPE)
    device_id = info.get(CONF_DEVICE_ID)
    token = key = ""
    lua_file = ""

    if device_id is not None and device_type:
        try:
            token, key = await flow._load_cached_token_key(
                device_id, device_type, info.get(CONF_SN8, "")
            )
        except Exception as err:
            _LOGGER.warning("cached token/key load failed: error=%s", err)
        lua_path = get_lua_file_path(
            flow.hass.config.config_dir, device_id, device_type,
            info.get(CONF_SN8, ""),
        )
        if lua_path.exists():
            lua_file = str(lua_path)

    return {
        "device_id": str(device_id) if device_id is not None else "",
        "ip_address": info.get(CONF_IP, "") or "",
        "device_type": f"0x{device_type:X}" if device_type else "",
        "protocol": str(info.get(CONF_PROTOCOL) or ProtocolVersion.V3),
        "device_name": info.get(CONF_DEVICE_NAME, "") or "",
        "sn": info.get(CONF_SN, "") or "",
        "sn8": info.get(CONF_SN8, "") or "",
        "token": token,
        "key": key,
        "lua_file": lua_file,
    }

def get_lua_storage_path(hass_config_dir: str) -> Path:
    return Path(hass_config_dir) / LUA_DEVICE_PATH

def get_lua_common_path(hass_config_dir: str) -> Path:
    return Path(hass_config_dir) / LUA_COMMON_PATH

def get_lua_custom_path(component_dir: str, device_type: int, sn8: str = "") -> Path:
    """Get path for custom Lua file in integration's lua folder.

    Custom Lua files are named T0x{device_type}_{sn8}.lua (without device_id).
    """
    if sn8:
        return Path(component_dir) / LUA_CUSTOM_PATH / f"T0x{hex(device_type)[2:].upper()}_{sn8}.lua"
    return Path(component_dir) / LUA_CUSTOM_PATH / f"T0x{hex(device_type)[2:].upper()}.lua"

def get_lua_file_path(hass_config_dir: str, device_id: int, device_type: int, sn8: str = "") -> Path:
    """Get path for cloud-downloaded Lua file in .storage directory."""
    if sn8:
        return get_lua_storage_path(hass_config_dir) / f"T0x{hex(device_type)[2:].upper()}_{sn8}.lua"
    return get_lua_storage_path(hass_config_dir) / f"T0x{hex(device_type)[2:].upper()}.lua"

def get_json_files_path(hass_config_dir: str) -> Path:
    return Path(hass_config_dir) / JSON_FILES_PATH

def get_device_json_path(hass_config_dir: str, device_id: int, device_type: int, sn8: str = "") -> Path:
    if sn8:
        return get_json_files_path(hass_config_dir) / f"T0x{hex(device_type)[2:].upper()}_{device_id}_{sn8}.json"
    return get_json_files_path(hass_config_dir) / f"T0x{hex(device_type)[2:].upper()}_{device_id}.json"

# Internal key on discovered device info caching the probed Lua file path
_LUA_FILE_CACHE_KEY = "_lua_file"

# Runtime strings for the select-device flow.
# NOTE: these keys are not allowed inside translation files by the
# HA/HACS translation validator, so they are kept as built-in constants.
_FLOW_STRINGS: dict[str, dict[str, str]] = {
    "en": {
        "pending_marker": "⏳ Pending",
        "unsupported_marker": "[Unsupported]",
        "reason_no_token": "V3 token/key unavailable",
        "reason_no_lua": "Lua file unavailable",
        "reason_no_status": "Initialization query returned insufficient data",
        "reason_protocol": "V2 0x0110 protocol not supported",
        "reason_cloud_no_lua": "Midea cloud has no Lua script for this model, cloud control unavailable",
        "reason_cloud_unbound": "Device is not bound to this Meiju account",
        "reason_cloud_offline": "Device is offline in the Midea app",
        "reason_cloud_no_data": "The cloud returned no status data (device offline or not cloud-queryable)",
        "offline_marker": "⚪ Offline",
        "already_added_notice": (
            "{count} discovered device(s) are already added to this integration "
            "and are not listed again."
        ),
        "pending_notice": "These device types are not adapted yet. They are added with the best available path, but may not expose any entities. Please open a GitHub issue to ask the original author for support: ",
    },
    "zh-Hans": {
        "pending_marker": "⏳ 待支持",
        "unsupported_marker": "[不支持]",
        "reason_no_token": "V3 无法获取有效 token/key",
        "reason_no_lua": "无法获取 Lua 文件",
        "reason_no_status": "初始化查询数据长度不足",
        "reason_protocol": "V2 0x0110 协议暂不支持",
        "reason_cloud_no_lua": "美居云端未提供该型号的 Lua 协议文件，无法通过云端控制",
        "reason_cloud_unbound": "该设备未绑定到当前美居账号",
        "reason_cloud_offline": "设备在美居显示离线",
        "reason_cloud_no_data": "云端未返回状态数据（设备离线或该型号无法云端查询）",
        "offline_marker": "⚪ 离线",
        "already_added_notice": "局域网扫描到 {count} 个已配置设备，不重复列出。",
        "pending_notice": "以下设备类型尚未适配，已按可用方式加入列表，可能没有可用实体。建议到 GitHub 提 Issue 找原作者支持：",
    },
}

async def _get_flow_strings(hass) -> dict[str, str]:
    """Resolve select-device flow strings for the user's language."""
    language = hass.config.language or "en"
    if language not in _FLOW_STRINGS and language.startswith("zh"):
        language = "zh-Hans"
    return _FLOW_STRINGS.get(language, _FLOW_STRINGS["en"])

def _device_fields(cloud_devices: dict, info: dict) -> tuple[str, str, str]:
    """Resolve the common display fields (name, model, protocol) of a device."""
    cloud_device = cloud_devices.get(info[CONF_DEVICE_ID], {})
    if cloud_device.get("name"):
        device_name = cloud_device["name"]
    elif info.get("unsupported_protocol") and info.get(CONF_IP):
        # V2 0x0110 devices have no cloud entry; identify them by LAN IP.
        device_name = f"{info[CONF_IP]}"
    else:
        device_name = DEVICE_TYPES.get(
            info[CONF_DEVICE_TYPE], f"T0x{info[CONF_DEVICE_TYPE]:02X}"
        )
    model = (
        cloud_device.get("model")
        or info.get(CONF_PRODUCT_MODEL)
        or (info.get(CONF_SN8) if info.get("unsupported_protocol") else "")
        or "-"
    )
    if info.get("unsupported_protocol"):
        protocol = "V2 0x0110"
    else:
        protocol = f"V{info.get(CONF_PROTOCOL) or ProtocolVersion.V3}"
    return device_name, model, protocol

def _device_label(cloud_devices: dict, info: dict) -> str:
    """Build the display label for a discovered device.

    Shows the connection type badge, device name, model, device type and
    protocol version.
    """
    device_name, model, protocol = _device_fields(cloud_devices, info)
    connection_type = info.get(CONF_CONNECTION_TYPE)
    badge = CONNECTION_TYPE_BADGES.get(connection_type) if connection_type else None
    if badge:
        return f"{badge} | {device_name} | {model} | T0x{info[CONF_DEVICE_TYPE]:02X} | {protocol}"
    return f"{device_name} | {model} | T0x{info[CONF_DEVICE_TYPE]:02X} | {protocol}"

def _reason_strings(strings: dict) -> dict[str, str]:
    """Resolve per-reason display text for unsupported devices."""
    return {
        "no_token": strings.get("reason_no_token", "V3 token/key unavailable"),
        "no_lua": strings.get("reason_no_lua", "Lua file unavailable"),
        "no_status": strings.get(
            "reason_no_status",
            "Initialization query returned insufficient data",
        ),
        "protocol": strings.get("reason_protocol", "V2 0x0110 protocol not supported"),
        "cloud_no_lua": strings.get(
            "reason_cloud_no_lua", "Midea cloud has no Lua script for this model"
        ),
        "cloud_unbound": strings.get(
            "reason_cloud_unbound", "Device is not bound to this Meiju account"
        ),
        "cloud_offline": strings.get(
            "reason_cloud_offline", "Device is offline in the Midea app"
        ),
        "cloud_no_data": strings.get(
            "reason_cloud_no_data", "The cloud returned no status data"
        ),
    }

async def _build_device_selector_options(flow) -> dict[str, str]:
    """Build the device options map for the multi-select form.

    Unsupported devices are listed in the step description instead. Devices
    whose type or Lua mapping is not adapted are still selectable, but they are
    tagged with the pending marker because they may expose no entities.
    """
    pending = getattr(flow, "_pending_devices", None) or {}
    marker = (
        await _get_flow_strings(flow.hass)
    ).get("pending_marker", "⏳ Pending")
    options = {}
    for did, info in flow._supported_devices.items():
        label = _device_label(flow._cloud_devices, info)
        if did in pending:
            label = f"{label} | {marker}"
        options[str(did)] = label
    return options

async def _build_already_added_notice(hass, count: int) -> str:
    """Build the notice listing devices skipped because they are configured."""
    if not count:
        return ""
    strings = await _get_flow_strings(hass)
    template = strings.get(
        "already_added_notice",
        "{count} device(s) are already added and are not listed again.",
    )
    return "\n\n" + template.format(count=count)

async def _build_pending_notice(
    hass, pending: dict, cloud_devices: dict
) -> str:
    """Build the description lines asking the author to support pending devices."""
    if not pending:
        return ""
    strings = await _get_flow_strings(hass)
    notice = strings.get(
        "pending_notice",
        "The following device types are not supported yet — please open a GitHub "
        "issue to ask the original author for support: ",
    )
    lines = [
        f"- {_device_fields(cloud_devices, info)[0]} | T0x{info[CONF_DEVICE_TYPE]:02X}"
        for info in pending.values()
    ]
    return "\n\n" + notice + "\n" + "\n".join(lines)

async def _build_unsupported_list(
    hass, discovered: dict, unsupported: dict, cloud_devices: dict
) -> str:
    """Build the description lines listing unsupported devices as badges."""
    if not unsupported:
        return ""
    strings = await _get_flow_strings(hass)
    marker = strings.get("unsupported_marker", "[Unsupported]")
    offline_marker = strings.get("offline_marker", "⚪ Offline")
    reasons = _reason_strings(strings)
    lines = [
        f"- {offline_marker if reason == 'cloud_offline' else marker} "
        f"{_device_label(cloud_devices, discovered[did])} | "
        f"{reasons.get(reason) or reasons['no_status']}"
        for did, reason in unsupported.items()
        if did in discovered
    ]
    return "\n\n" + "\n".join(lines)

async def _probe_device_resources(flow, info: dict) -> str:
    """Ensure token/key (V3 only) and Lua file for a discovered device.

    Probed values are cached back into info (CONF_TOKEN/CONF_KEY for V3,
    _lua_file for the Lua path) so later steps can reuse them.
    Returns "ok", "no_token", "no_lua" or "no_status".
    """
    device_id = info[CONF_DEVICE_ID]
    device_type = info.get(CONF_DEVICE_TYPE)
    protocol = info.get(CONF_PROTOCOL) or ProtocolVersion.V3
    is_v3 = protocol == ProtocolVersion.V3

    token = key = ""
    if is_v3:
        token = info.get(CONF_TOKEN) or ""
        key = info.get(CONF_KEY) or ""
        if not (token and key):
            try:
                token, key, _ = await flow._acquire_validated_token_key(
                    device_id, info[CONF_IP], DEFAULT_PORT, protocol,
                    udpid=info.get(CONF_UDPID),
                    device_type=device_type,
                    sn8=info.get(CONF_SN8, ""),
                )
            except (socket.error, OSError, ValueError, json.JSONDecodeError) as err:
                _LOGGER.error("get token/key failed: device_id=%s error=%s", device_id, err)
                token = key = ""
            info[CONF_TOKEN] = token
            info[CONF_KEY] = key
        if not (token and key):
            return "no_token"

    lua_file = info.get(_LUA_FILE_CACHE_KEY) or ""
    if not lua_file:
        try:
            if flow._user_cloud:
                cloud_device = flow._cloud_devices.get(device_id, {})
                if cloud_device:
                    info[CONF_SN] = cloud_device.get("sn") or info.get(CONF_SN, "")
                    info[CONF_SN8] = cloud_device.get("sn8") or info.get(CONF_SN8, "")
                    info[CONF_PRODUCT_MODEL] = cloud_device.get("model") or info.get(CONF_PRODUCT_MODEL, "")
                    info[CONF_MODEL_NUMBER] = cloud_device.get("model_number") or info.get(CONF_MODEL_NUMBER, "")
                    info[CONF_DEVICE_NAME] = cloud_device.get("name") or info.get(CONF_DEVICE_NAME, "")
                    info[CONF_MANUFACTURER_CODE] = cloud_device.get("manufacturer_code") or info.get(CONF_MANUFACTURER_CODE, "0000")
                    info[CONF_CATEGORY] = cloud_device.get("category") or info.get(CONF_CATEGORY, "")
                    info[CONF_BRAND] = cloud_device.get("brand") or info.get(CONF_BRAND, "")
                    info[CONF_HOME_NAME] = cloud_device.get("home_name", "")
                    info[CONF_ROOM_NAME] = cloud_device.get("room_name", "")

                sn = info.get(CONF_SN, "")
                sn8 = info.get(CONF_SN8, "")
                manufacturer_code = info.get(CONF_MANUFACTURER_CODE, sn[:4] or "0000")
                lua_storage_dir = get_lua_storage_path(flow.hass.config.config_dir)
                lua_storage_dir.mkdir(parents=True, exist_ok=True)

                success, downloaded_lua = await download_lua_file(
                    flow.hass,
                    flow._user_cloud._access_token,
                    sn,
                    device_type,
                    manufacturer_code,
                    info.get(CONF_MODEL_NUMBER),
                )

                if success:
                    if sn8:
                        lua_path = lua_storage_dir / f"T0x{hex(device_type)[2:].upper()}_{sn8}.lua"
                    else:
                        lua_path = lua_storage_dir / f"T0x{hex(device_type)[2:].upper()}.lua"

                    await flow.hass.async_add_executor_job(write_file, lua_path, downloaded_lua)
                    lua_file = str(lua_path)
                    _LOGGER.info("lua file downloaded: path=%s", lua_file)
        except (socket.error, OSError, ValueError, json.JSONDecodeError) as err:
            _LOGGER.error("lua download failed: device_id=%s error=%s", device_id, err)

        if not lua_file:
            lua_path = get_lua_file_path(
                flow.hass.config.config_dir, device_id, device_type, info.get(CONF_SN8, "")
            )
            if lua_path.exists():
                lua_file = str(lua_path)

        info[_LUA_FILE_CACHE_KEY] = lua_file

    if not lua_file:
        return "no_lua"

    # Initialization query validation: the device must answer the initial
    # status query with data of sufficient length to be parseable
    success, error = await validate_device(
        flow.hass,
        device_id,
        info[CONF_IP],
        DEFAULT_PORT,
        token,
        key,
        lua_file,
        protocol,
        sn=info.get(CONF_SN, ""),
        sn8=info.get(CONF_SN8, ""),
        device_type=device_type or 0,
    )
    if not success:
        _LOGGER.warning(
            "initial query failed: device_id=%s error=%s", device_id, error
        )
        return "no_status"

    return "ok"

def _shared_cloud_client(hass, account: str):
    """Return the cloud client already used by the running integration.

    Logging in again with the same account invalidates the running token (the
    cloud keeps one session per account) and pushes a "new device signed in"
    alert to the user, so probing must reuse the existing client when possible.
    """
    shared = hass.data.get(DOMAIN, {}).get("cloud_shared", {})
    return (shared.get("clients") or {}).get(f"meiju:{account}")

def _mapping_platforms(mapping: dict | None) -> set[str]:
    """Return the platform names a device mapping defines entities for."""
    entities = (mapping or {}).get("entities") or {}
    return {str(getattr(platform, "value", platform)).lower() for platform in entities}

async def _probe_cloud_v2(flow, device_id: int, info: dict) -> str | None:
    """Probe whether the Midea cloud answers the Thing Model query.

    Returns None when the property query returned data, otherwise the reason
    ("cloud_unbound", "cloud_no_data"). The mapping is checked separately by
    the caller: a device whose type has no cloud_v2 mapping is still added (it
    answers the cloud) but is flagged as pending support.
    """
    cloud_device = (getattr(flow, "_cloud_devices", None) or {}).get(device_id)
    cloud_client = getattr(flow, "_user_cloud", None)
    if cloud_device is None or cloud_client is None:
        _LOGGER.debug(
            "cloud_v2 probe failed: device_id=%s reason=not_in_account",
            device_id,
        )
        return "cloud_unbound"

    try:
        properties = await cloud_client.query_thing_properties(device_id)
    except Exception as err:
        _LOGGER.warning(
            "cloud_v2 probe failed: device_id=%s error=%s",
            device_id, err,
        )
        return "cloud_no_data"
    if not properties:
        _LOGGER.debug(
            "cloud_v2 probe failed: device_id=%s reason=empty_properties",
            device_id,
        )
        return "cloud_no_data"
    _LOGGER.info(
        "cloud_v2 probe ok: device_id=%s properties=%d",
        device_id, len(properties),
    )
    return None

async def _probe_cloud_v1(flow, device_id: int, info: dict) -> str | None:
    """Probe whether a discovered device is usable through cloud_v1.

    Only the Meiju account is supported: the device must be bound to the
    account and answer the cloud Lua status query (/mjl/v1/device/status/lua/get,
    ref: midea_odm_device's v1_luaget devices).

    Returns None when the device answers, otherwise the unsupported reason
    ("" when the failure is generic and the caller should keep its own reason).
    """
    meiju = getattr(flow, "_user_cloud", None)
    cloud_devices = getattr(flow, "_cloud_devices", None) or {}
    if meiju is None:
        return ""
    if device_id not in cloud_devices:
        _LOGGER.debug(
            "cloud_v1 probe skipped: device_id=%s reason=not_in_account",
            device_id,
        )
        return "cloud_unbound"

    device_type = info.get(CONF_DEVICE_TYPE)
    cloud_device = cloud_devices.get(device_id) or {}
    model = info.get(CONF_PRODUCT_MODEL) or cloud_device.get("model", "")
    sn8 = info.get(CONF_SN8) or cloud_device.get("sn8", "")
    category = info.get(CONF_CATEGORY) or cloud_device.get("category", "")

    mapping = get_device_mapping(device_type, model, sn8, category)
    # Same query conversion as CloudV1Device so the probe sends the queries the
    # runtime polling loop will send (e.g. {"db"} -> {"query_type": "db"}).
    queries = [
        build_query_params(query_config)
        for query_config in (mapping.get("initial_query") or [{}])
    ] or [{}]

    reason = ""
    previous_error = getattr(meiju, "_last_error", None)
    for query in queries:
        try:
            response = await meiju.get_device_status(device_id, query)
        except Exception as err:
            _LOGGER.debug(
                "cloud_v1 probe failed: device_id=%s query=%s error=%s",
                device_id, query, err,
            )
            continue
        if response:
            _LOGGER.info("cloud_v1 probe ok: device_id=%s query=%s", device_id, query)
            return None
        last_error = getattr(meiju, "_last_error", None)
        if not last_error or last_error == previous_error:
            # No fresh cloud error for this query: the cloud answered but had
            # no status data (typical for an offline device).
            reason = reason or "cloud_no_data"
            continue
        previous_error = last_error
        _LOGGER.debug(
            "cloud_v1 probe failed: device_id=%s query=%s code=%s msg=%s",
            device_id, query, last_error[0], last_error[1],
        )
        # 1318 / "lua script not exist": Midea has no Lua script for this
        # model, so neither the cloud status nor the control endpoint can
        # drive it (cloud_v1 is Lua-based by design).
        if last_error[0] == 1318 or "lua" in str(last_error[1] or "").lower():
            reason = "cloud_no_lua"
        elif last_error[0] == 1307 or "offline" in str(last_error[1] or "").lower():
            reason = "cloud_offline"
        else:
            reason = reason or "cloud_no_data"
    return reason

def _build_cloud_device_data(info: dict, cloud_device: dict) -> dict:
    """Build device_data for a cloud-connected device (no LAN resources)."""
    device_type = info.get(CONF_DEVICE_TYPE)
    sn = cloud_device.get("sn") or info.get(CONF_SN, "")
    return {
        CONF_DEVICE_ID: info[CONF_DEVICE_ID],
        CONF_IP: "",
        CONF_PORT: DEFAULT_PORT,
        CONF_DEVICE_TYPE: hex(device_type),
        CONF_SN: sn,
        CONF_SN8: cloud_device.get("sn8") or info.get(CONF_SN8, ""),
        CONF_PRODUCT_MODEL: cloud_device.get("model") or info.get(CONF_PRODUCT_MODEL, ""),
        CONF_MODEL_NUMBER: cloud_device.get("model_number") or info.get(CONF_MODEL_NUMBER, ""),
        CONF_DEVICE_NAME: cloud_device.get("name") or info.get(CONF_DEVICE_NAME, ""),
        CONF_MANUFACTURER_CODE: (
            cloud_device.get("manufacturer_code")
            or info.get(CONF_MANUFACTURER_CODE)
            or sn[:4]
            or "0000"
        ),
        CONF_CATEGORY: cloud_device.get("category") or info.get(CONF_CATEGORY, ""),
        CONF_BRAND: cloud_device.get("brand") or info.get(CONF_BRAND, ""),
        CONF_TOKEN: "",
        CONF_KEY: "",
        CONF_LUA_FILE: "",
        CONF_PROTOCOL: info.get(CONF_PROTOCOL) or ProtocolVersion.V3,
        CONF_HOME_NAME: cloud_device.get("home_name", ""),
        CONF_ROOM_NAME: cloud_device.get("room_name", ""),
        CONF_CONNECTION_TYPE: info.get(
            CONF_CONNECTION_TYPE, CONNECTION_TYPE_CLOUD_V2
        ),
    }

async def _store_cloud_device(flow, info: dict) -> None:
    """Store a cloud device entry without running LAN validation."""
    device_id = info[CONF_DEVICE_ID]
    cloud_device = (getattr(flow, "_cloud_devices", None) or {}).get(device_id) or {}

    device_data = _build_cloud_device_data(info, cloud_device)
    existing_index = next(
        (i for i, d in enumerate(flow._devices_data) if d.get(CONF_DEVICE_ID) == device_id),
        None
    )
    if existing_index is not None:
        flow._devices_data[existing_index] = device_data
    else:
        flow._devices_data.append(device_data)

    await flow.hass.async_add_executor_job(flow._save_device_to_json, device_data)
    _LOGGER.info(
        "cloud device added: device_id=%s connection_type=%s",
        device_id, device_data.get(CONF_CONNECTION_TYPE),
    )

async def _resolve_0110_cloud_ids(flow) -> None:
    """Map V2 0x0110 broadcasts to their cloud appliance id using the LAN IP.

    A 0x0110 reply does not expose a usable appliance id, but the Meiju cloud
    reports each appliance's current LAN IP (linkType / routerIpV4), so the IP
    from the broadcast identifies the cloud entry.
    """
    meiju = getattr(flow, "_user_cloud", None)
    cloud_devices = getattr(flow, "_cloud_devices", None) or {}
    if meiju is None or not cloud_devices:
        return
    resolved: dict = {}
    for did, info in flow._discovered_devices.items():
        cloud_id = None
        if info.get("unsupported_protocol"):
            device_type = info.get(CONF_DEVICE_TYPE)
            ip_address = info.get(CONF_IP)
            for candidate, cloud_device in cloud_devices.items():
                if cloud_device.get("type") != device_type:
                    continue
                if await meiju.get_device_ip(candidate) == ip_address:
                    cloud_id = candidate
                    break
        if cloud_id is None or cloud_id == did:
            resolved[did] = info
            continue
        _LOGGER.info(
            "resolved 0x0110 cloud id by ip: lan_id=%s cloud_id=%s ip=%s",
            did, cloud_id, info.get(CONF_IP),
        )
        info[CONF_DEVICE_ID] = cloud_id
        resolved[cloud_id] = info
    flow._discovered_devices = resolved

async def _merge_cloud_only_devices(flow) -> None:
    """Add account-bound devices the LAN scan could not find as candidates.

    Some cloud devices never answer the LAN discovery protocol, so hybrid
    mode would silently lose them: the candidate list only holds discovered
    devices. Add them as cloud candidates (``cloud_only``) so the cloud_v2 /
    cloud_v1 probes can decide how to add them.
    """
    if not getattr(flow, "_hybrid", True):
        return
    cloud_devices = getattr(flow, "_cloud_devices", None) or {}
    if not cloud_devices:
        return
    configured_ids = getattr(flow, "_configured_device_ids", None) or set()
    # Only offer devices of the home the integration already covers: the
    # account may hold appliances of other homes the user does not want here.
    current_homes = {
        cloud_devices[did].get("home_name")
        for did in configured_ids
        if did in cloud_devices and cloud_devices[did].get("home_name")
    }
    if not current_homes:
        current_homes = {
            d.get(CONF_HOME_NAME)
            for d in (getattr(flow, "_devices_data", None) or [])
            if d.get(CONF_HOME_NAME)
        }
    # 0x0110 LAN replies carry no usable cloud id; skipping by type avoids
    # listing the same appliance twice.
    unresolved_types = {
        info.get(CONF_DEVICE_TYPE)
        for info in flow._discovered_devices.values()
        if info.get("unsupported_protocol")
    }

    added = 0
    for cloud_id, cloud_device in cloud_devices.items():
        if cloud_id in flow._discovered_devices or cloud_id in configured_ids:
            continue
        home_name = cloud_device.get("home_name") or ""
        if current_homes and home_name not in current_homes:
            _LOGGER.debug(
                "cloud-only candidate skipped: device_id=%s reason=other_home home=%s",
                cloud_id, home_name,
            )
            continue
        device_type = cloud_device.get("type") or 0
        if device_type in unresolved_types:
            continue
        flow._discovered_devices[cloud_id] = {
            CONF_DEVICE_ID: cloud_id,
            CONF_IP: "",
            CONF_DEVICE_TYPE: device_type,
            CONF_SN: cloud_device.get("sn") or "",
            CONF_SN8: cloud_device.get("sn8") or "",
            CONF_PROTOCOL: ProtocolVersion.V3,
            CONF_PRODUCT_MODEL: cloud_device.get("model") or "",
            CONF_MODEL_NUMBER: cloud_device.get("model_number") or "",
            CONF_DEVICE_NAME: cloud_device.get("name") or "",
            CONF_MANUFACTURER_CODE: cloud_device.get("manufacturer_code") or "0000",
            CONF_BRAND: cloud_device.get("brand") or "",
            CONF_CATEGORY: cloud_device.get("category") or "",
            "cloud_only": True,
            # The cloud already knows whether the appliance is online; probing
            # an offline device only produces misleading failures.
            "cloud_offline": not cloud_device.get("online", True),
        }
        added += 1
    if added:
        _LOGGER.info("cloud-only candidates added: count=%d", added)

def _log_classified(device_id: int, info: dict, bucket: str) -> None:
    """Log the classification result of a single discovered device."""
    device_type = info.get(CONF_DEVICE_TYPE) or 0
    _LOGGER.info(
        "device classified: device_id=%s ip=%s type=0x%02X bucket=%s",
        device_id, info.get(CONF_IP, "-"), device_type, bucket,
    )

async def _classify_discovered_devices(flow) -> tuple[dict, dict, dict]:
    """Classify discovered devices into (supported, unsupported, pending).

    Probes each device independently and tags it with its resolved
    CONF_CONNECTION_TYPE, so two units of the same model can end up on
    different paths (a LAN-capable unit keeps local control while a unit that
    only answers the cloud is reached through cloud_v2 / cloud_v1).

    - lan: local validation succeeded and the type is supported
    - cloud_v1: the Lua mapping can decode the device and the cloud still
      serves its Lua script, so it is probed right after LAN; the Lua path
      keeps full control while the Thing Model may be partial
    - cloud_v2: LAN and the Lua path failed, but the device is in the Meiju
      account and answers the Thing Model property query; a type without a
      cloud_v2 mapping is still added and flagged as pending support
    - pending: the device is added over LAN or cloud_v1, but it has no Lua
      mapping (empty entity set) or its type is not listed in DEVICE_TYPES, so
      the selection page asks the author for support
    - unsupported: none of the probes succeeded
    """
    supported: dict = {}
    unsupported: dict = {}
    pending: dict = {}
    # LAN-only mode keeps the original behaviour and skips the cloud probes.
    hybrid = getattr(flow, "_hybrid", True)

    # 0x0110 broadcasts carry no usable id; align them with the cloud entry by IP
    # so the cloud_v1 probe and the stored config entry use the appliance id.
    if hybrid:
        await _resolve_0110_cloud_ids(flow)
        await _merge_cloud_only_devices(flow)

    for did, info in flow._discovered_devices.items():
        try:
            # V2 0x0110 devices cannot speak TCP, so the LAN probe is pointless.
            unsupported_protocol = bool(info.get("unsupported_protocol"))
            status = "protocol" if unsupported_protocol else ""

            # A device the cloud reports offline cannot be probed: neither the
            # Thing properties nor the cloud Lua query returns data while it is
            # offline, so label it as offline instead of unsupported.
            if info.get("cloud_offline"):
                unsupported[did] = "cloud_offline"
                _log_classified(did, info, "cloud_offline")
                continue

            # 1) LAN validation comes first: a unit that speaks the local
            # protocol keeps local control even when the same model also
            # answers the cloud Thing Model. Cloud-only candidates have no LAN
            # address, so they skip straight to the cloud probes below.
            if not unsupported_protocol and not info.get("cloud_only"):
                status = await _probe_device_resources(flow, info)
                if status == "ok":
                    # Unadapted types are still added over LAN, but they are also
                    # listed in the notice asking the author for support.
                    if info.get(CONF_DEVICE_TYPE) not in DEVICE_TYPES:
                        pending[did] = info
                    info[CONF_CONNECTION_TYPE] = CONNECTION_TYPE_LAN
                    supported[did] = info
                    _log_classified(did, info, "lan")
                    continue

            if hybrid and not unsupported_protocol:
                cloud_info = (getattr(flow, "_cloud_devices", None) or {}).get(did) or {}
                device_type = info.get(CONF_DEVICE_TYPE) or 0
                model = info.get(CONF_PRODUCT_MODEL) or cloud_info.get("model", "")
                sn8 = info.get(CONF_SN8) or cloud_info.get("sn8", "")
                category = info.get(CONF_CATEGORY) or cloud_info.get("category", "")

                # 2) cloud_v1 first: a downloadable Lua script means the Lua
                # path works, so the Thing API is only the fallback for devices
                # whose Lua the cloud no longer serves.
                cloud_reason = await _probe_cloud_v1(flow, did, info)
                if cloud_reason is None:
                    # An empty Lua mapping still yields a device, but it will
                    # expose no entities, so flag it as pending support.
                    if not _mapping_platforms(
                        get_device_mapping(device_type, model, sn8, category)
                    ):
                        pending[did] = info
                    info[CONF_CONNECTION_TYPE] = CONNECTION_TYPE_CLOUD_V1
                    supported[did] = info
                    _log_classified(did, info, "cloud_v1(preferred)")
                    continue
                status = status or cloud_reason

                # 3) cloud_v2 (Thing Model) for units the Lua path cannot serve.
                v2_reason = await _probe_cloud_v2(flow, did, info)
                if v2_reason is None:
                    # A missing Thing mapping means the device will expose no
                    # entities: add it anyway and flag it as pending support.
                    if not has_cloud_v2_mapping(device_type, model, sn8, category):
                        pending[did] = info
                    info[CONF_CONNECTION_TYPE] = CONNECTION_TYPE_CLOUD_V2
                    supported[did] = info
                    _log_classified(did, info, "cloud_v2")
                    continue
                status = status or v2_reason

            elif hybrid:
                # V2 0x0110 devices cannot speak TCP or the Thing API, so
                # cloud_v1 is their only remaining path.
                cloud_reason = await _probe_cloud_v1(flow, did, info)
                if cloud_reason is None:
                    if not _mapping_platforms(
                        get_device_mapping(
                            info.get(CONF_DEVICE_TYPE) or 0,
                            info.get(CONF_PRODUCT_MODEL) or "",
                            info.get(CONF_SN8) or "",
                            info.get(CONF_CATEGORY) or "",
                        )
                    ):
                        pending[did] = info
                    info[CONF_CONNECTION_TYPE] = CONNECTION_TYPE_CLOUD_V1
                    supported[did] = info
                    _log_classified(did, info, "cloud_v1")
                    continue
                status = status or cloud_reason

            unsupported[did] = status
            _log_classified(did, info, f"unsupported({status or 'unknown'})")
        except Exception as err:  # noqa: BLE001 - a probe must never drop a device
            # Keep the device visible in the unsupported list instead of
            # aborting the whole step (which hides every device from the user).
            _LOGGER.warning(
                "device probe error: device_id=%s error=%s", did, err,
            )
            unsupported[did] = ""

    _LOGGER.info(
        "classification done: supported=%d unsupported=%d pending=%d",
        len(supported), len(unsupported), len(pending),
    )

    # Best effort: cache the App plugin package of every addable device so new
    # models can be adapted from their UI bundle without a manual download.
    for did, info in supported.items():
        await _ensure_plugin_file(flow, did, info)

    return supported, unsupported, pending

async def _ensure_plugin_file(flow, device_id: int, info: dict) -> None:
    """Download the App plugin package of a device, if the cloud offers one."""
    cloud = getattr(flow, "_user_cloud", None)
    if cloud is None:
        return
    cloud_device = (getattr(flow, "_cloud_devices", None) or {}).get(device_id) or {}
    if not cloud_device:
        return
    try:
        await ensure_plugin_file(
            flow.hass,
            cloud,
            appliance_code=device_id,
            device_type=info.get(CONF_DEVICE_TYPE) or cloud_device.get("type") or 0,
            sn8=info.get(CONF_SN8) or cloud_device.get("sn8", ""),
            model_number=str(
                info.get(CONF_MODEL_NUMBER) or cloud_device.get("model_number") or "0"
            ),
            manufacturer_code=info.get(CONF_MANUFACTURER_CODE)
            or cloud_device.get("manufacturer_code", "0000"),
            smart_product_id=str(cloud_device.get("smart_product_id") or ""),
        )
    except Exception as err:  # noqa: BLE001 - plugin files are optional
        _LOGGER.debug("plugin download failed: device_id=%s error=%s", device_id, err)


class MideaSmartHomeConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    def __init__(self):
        self._discovered_devices: dict = {}
        self._selected_devices: list = []
        self._current_device_index: int = 0
        self._devices_data: list = []
        self._account: str = None
        self._password: str = None
        self._scan_address: str = "auto"
        self._scan_mode: str = "broadcast"
        self._session: ClientSession = None
        self._user_cloud = None
        self._existing_entry: config_entries.ConfigEntry | None = None
        self._cloud_devices: dict = {}
        self._supported_devices: dict = {}
        self._unsupported_devices: dict = {}
        self._pending_devices: dict = {}
        self._hybrid: bool = True
        self._configured_device_ids: set = set()
        self._already_added_count: int = 0

    async def _cleanup_session(self):
        if self._session:
            await self._session.close()
            self._session = None

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        return self.async_show_menu(
            step_id="user",
            menu_options=["local_add_device", "auto_add_device", "manual_add_device"],
        )

    async def async_step_local_add_device(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """LAN-only mode: keep the original local-only behaviour."""
        self._hybrid = False
        return await self._async_auto_add(user_input)

    async def async_step_auto_add_device(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Hybrid mode: probe LAN > cloud_v1 > cloud_v2."""
        self._hybrid = True
        return await self._async_auto_add(user_input)

    async def _async_auto_add(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        errors = {}

        if user_input is not None:
            self._account = user_input.get(CONF_ACCOUNT)
            self._password = user_input.get(CONF_PASSWORD)
            self._scan_address = user_input.get("scan_address", "auto")
            self._scan_mode = user_input.get("scan_mode", "broadcast")

            existing_entries = self.hass.config_entries.async_entries(DOMAIN)
            for entry in existing_entries:
                entry_account = entry.data.get(CONF_ACCOUNT)
                if entry_account == self._account:
                    self._existing_entry = entry
                    self._devices_data = list(entry.data.get("devices", []))
                    break

            return await self.async_step_discover()

        return self._show_auto_add_form()

    def _show_auto_add_form(self, error_key: str = "") -> FlowResult:
        """Show the account form, optionally with an error.

        Keeps already-entered values prefilled when re-shown after a
        cloud login failure (e.g. wrong password, account locked).
        """
        schema = vol.Schema({
            vol.Required(
                CONF_ACCOUNT, description={"suggested_value": self._account}
            ): str,
            vol.Required(
                CONF_PASSWORD, description={"suggested_value": self._password}
            ): str,
            vol.Optional(
                "scan_address",
                default="auto",
                description={"suggested_value": self._scan_address or "auto"},
            ): str,
            vol.Optional(
                "scan_mode", default=self._scan_mode or "broadcast"
            ): SelectSelector(
                SelectSelectorConfig(
                    options=["broadcast", "unicast"],
                    translation_key="scan_mode",
                    mode=SelectSelectorMode.DROPDOWN,
                )
            ),
        })
        return self.async_show_form(
            step_id="auto_add_device" if self._hybrid else "local_add_device",
            data_schema=schema,
            errors={"base": error_key} if error_key else None,
        )

    async def async_step_manual_add_device(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Manual mode step 1: local network scan (no cloud login)."""
        if user_input is not None:
            self._scan_address = user_input.get("scan_address", "auto")
            self._scan_mode = user_input.get("scan_mode", "broadcast")
            return await self.async_step_manual_scan()

        return self.async_show_form(
            step_id="manual_add_device",
            data_schema=_SCAN_FORM_SCHEMA,
        )

    async def async_step_manual_scan(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Manual mode step 2: discover devices locally (no cloud login)."""
        self._discovered_devices = await _async_discover_devices(
            self.hass, self._scan_address, self._scan_mode
        )

        existing_device_ids = _get_configured_device_ids(self.hass) | {
            d.get(CONF_DEVICE_ID) for d in self._devices_data
        }
        self._discovered_devices = {
            did: info for did, info in self._discovered_devices.items()
            if did not in existing_device_ids
        }

        if not self._discovered_devices:
            # Nothing discovered (or all already added): fall back to direct entry
            return await self.async_step_manual_direct_entry()

        return self.async_show_menu(
            step_id="manual_scan",
            menu_options=["manual_select_device", "manual_direct_entry"],
            description_placeholders={
                "device_count": str(len(self._discovered_devices)),
            },
        )

    async def async_step_manual_select_device(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        if user_input is not None:
            selected = [int(did) for did in user_input.get("devices", [])]
            if selected:
                self._selected_devices = [
                    self._discovered_devices[did] for did in selected
                ]
                self._current_device_index = 0
                return await self.async_step_manual_device()

        options = _build_manual_device_selector_options(self._discovered_devices)
        return self.async_show_form(
            step_id="manual_select_device",
            data_schema=vol.Schema({
                vol.Required(
                    "devices",
                    description={"suggested_value": list(options.keys())},
                ): cv.multi_select(options),
            }),
        )

    async def async_step_manual_direct_entry(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Direct manual entry for devices that cannot be discovered."""
        self._selected_devices = [{}]
        self._current_device_index = 0
        return await self.async_step_manual_device()

    async def async_step_manual_device(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Manual mode step 3: per-device form with prefilled known info."""
        if self._current_device_index >= len(self._selected_devices):
            return await self.async_step_manual_device_added()

        current_device = self._selected_devices[self._current_device_index]
        errors: dict[str, str] = {}

        if user_input is not None:
            errors = await _process_manual_device(self, user_input)
            if errors is None:
                self._current_device_index += 1
                return await self.async_step_manual_device()

        prefill = await _manual_device_prefill(self, current_device)
        if user_input is not None:
            _apply_manual_user_input(prefill, user_input)

        return self.async_show_form(
            step_id="manual_device",
            data_schema=_build_manual_device_schema(**prefill),
            errors=errors or None,
            description_placeholders={
                "progress": f"({self._current_device_index + 1}/{len(self._selected_devices)})",
            },
        )

    async def async_step_manual_device_added(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        return self.async_show_menu(
            step_id="manual_device_added",
            menu_options=["manual_add_device", "manual_finish"],
            description_placeholders={
                "device_count": str(len(self._devices_data)),
            },
        )

    async def async_step_manual_finish(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        await self._cleanup_session()

        if not self._devices_data:
            return self.async_abort(reason="no_devices")

        device_names = [
            d.get(CONF_DEVICE_NAME) or f"Device {d.get(CONF_DEVICE_ID)}"
            for d in self._devices_data
        ]
        return self.async_create_entry(
            title=f"Midea | Manual | {', '.join(device_names)}",
            data={
                "devices": self._devices_data,
                "setup_mode": SETUP_MODE_MANUAL,
            },
        )

    async def async_step_discover(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        self._discovered_devices = await _async_discover_devices(
            self.hass, self._scan_address, self._scan_mode
        )

        if not self._discovered_devices and not self._hybrid:
            return self.async_show_form(
                step_id="discover",
                errors={"base": "no_devices_found"},
            )

        existing_device_ids = {d.get(CONF_DEVICE_ID) for d in self._devices_data}
        self._configured_device_ids = existing_device_ids
        discovered_count = len(self._discovered_devices)
        self._discovered_devices = {
            did: info for did, info in self._discovered_devices.items()
            if did not in existing_device_ids
        }
        self._already_added_count = discovered_count - len(self._discovered_devices)

        if not self._discovered_devices and not self._hybrid:
            return self.async_show_form(
                step_id="discover",
                errors={"base": "all_devices_added"},
            )

        shared_client = _shared_cloud_client(self.hass, self._account)
        if shared_client is not None and getattr(shared_client, "_access_token", None):
            _LOGGER.info(
                "reuse shared cloud client: account=%s", self._account
            )
            self._user_cloud = shared_client
            self._cloud_devices = await self._user_cloud.list_appliances(home_id=None) or {}
            lua_common_dir = get_lua_common_path(self.hass.config.config_dir)
            await self._download_common_lua_files(lua_common_dir)
            return await self._async_after_discovery()

        if self._session is None:
            self._session = ClientSession()

            try:
                from .midea_lib.cloud import get_midea_cloud

                self._user_cloud = get_midea_cloud(
                    cloud_name="Meiju Cloud",
                    session=self._session,
                    account=self._account,
                    password=self._password,
                )

                try:
                    login_ok = await self._user_cloud.login()
                except CloudLoginError as err:
                    _LOGGER.warning("cloud login failed: error=%s", err)
                    await self._cleanup_session()
                    return self._show_auto_add_form(err.error_key)

                if not login_ok:
                    _LOGGER.warning("cloud login failed: reason=no_response")
                    await self._cleanup_session()
                    return self._show_auto_add_form("cannot_connect")

                _LOGGER.info("cloud login success: account=%s", self._account)

                self._cloud_devices = await self._user_cloud.list_appliances(home_id=None) or {}
                _LOGGER.debug("cloud devices listed: count=%d", len(self._cloud_devices))

                lua_common_dir = get_lua_common_path(self.hass.config.config_dir)
                await self._download_common_lua_files(lua_common_dir)

            except (json.JSONDecodeError, OSError) as err:
                _LOGGER.error("cloud login setup failed: error=%s", err)
                await self._cleanup_session()
                return self.async_abort(reason="auth_failed")

        return await self._async_after_discovery()

    async def _async_after_discovery(self) -> FlowResult:
        """Merge cloud-only candidates and show the device selection step.

        Hybrid mode also offers account-bound devices that never answered the
        LAN scan, so a device that is only reachable through the cloud is not
        silently missing from the candidate list.
        """
        if self._hybrid:
            await _merge_cloud_only_devices(self)
        if not self._discovered_devices:
            return self.async_show_form(
                step_id="discover",
                errors={
                    "base": (
                        "all_devices_added"
                        if self._already_added_count
                        else "no_devices_found"
                    )
                },
            )
        return await self.async_step_select_device()

    async def async_step_select_device(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        (
            self._supported_devices,
            self._unsupported_devices,
            self._pending_devices,
        ) = await _classify_discovered_devices(self)

        return self.async_show_menu(
            step_id="select_device",
            menu_options=["select_device_continue", "select_device_rescan"],
            description_placeholders={
                "device_count": str(len(self._supported_devices)),
            },
        )

    async def async_step_select_device_continue(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        options = await _build_device_selector_options(self)
        if user_input is not None:
            allowed = set(self._supported_devices)
            selected = [
                did for did in user_input.get("devices", [])
                if int(did) in allowed
            ]
            if selected:
                self._selected_devices = [
                    self._supported_devices.get(int(did)) or self._discovered_devices[int(did)]
                    for did in selected
                ]
                self._current_device_index = 0
                return await self.async_step_get_token()
            if not options:
                return self.async_abort(reason="no_devices")

        # Without addable devices there is nothing to select: show only the
        # description (offline / unsupported notices) instead of an empty
        # multi-select field.
        data_schema = None
        if options:
            data_schema = vol.Schema({
                vol.Required(
                    "devices",
                    description={"suggested_value": list(options)},
                ): cv.multi_select(options),
            })
        return self.async_show_form(
            step_id="select_device_continue",
            data_schema=data_schema,
            description_placeholders={
                "pending_notice": await _build_pending_notice(
                    self.hass, self._pending_devices, self._cloud_devices,
                ),
                "unsupported_list": await _build_unsupported_list(
                    self.hass, self._discovered_devices, self._unsupported_devices,
                    self._cloud_devices,
                ),
                "already_added_notice": await _build_already_added_notice(
                    self.hass, self._already_added_count,
                ),
            },
        )

    async def async_step_select_device_rescan(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        return await self.async_step_discover()

    def _save_device_to_json(self, device_data: dict):
        """Save device data to JSON file."""
        try:
            json_dir = get_json_files_path(self.hass.config.config_dir)
            json_dir.mkdir(parents=True, exist_ok=True)

            device_id = device_data.get(CONF_DEVICE_ID)
            device_type_str = device_data.get(CONF_DEVICE_TYPE)
            sn8 = device_data.get(CONF_SN8, "")

            if not device_id or not device_type_str:
                return

            # Convert device_type from string to integer
            try:
                device_type = int(device_type_str, 16)
            except ValueError:
                _LOGGER.error("invalid device type format: value=%s", device_type_str)
                return

            json_path = get_device_json_path(self.hass.config.config_dir, device_id, device_type, sn8)

            # Read existing data if file exists
            existing_data = {}
            if json_path.exists():
                try:
                    with open(json_path, 'r', encoding='utf-8') as f:
                        existing_data = json.load(f)
                except (json.JSONDecodeError, OSError) as e:
                    _LOGGER.error("existing json read failed: error=%s", e)

            # Update with new data
            existing_data.update(device_data)

            # Write back to file
            with open(json_path, 'w', encoding='utf-8') as f:
                json.dump(existing_data, f, indent=2, ensure_ascii=False)

            _LOGGER.info("device data saved: path=%s", json_path)
        except (json.JSONEncodeError, OSError) as e:
            _LOGGER.error("device data save failed: error=%s", e)

    async def _validate_token_key(
        self,
        device_id: int,
        ip_address: str,
        port: int,
        token: str,
        key: str,
        label: str = "",
    ) -> bool:
        """Validate token/key by attempting V3 authentication handshake.

        ``label`` identifies the token source (e.g. local_cache / cloud_method1)
        so repeated failures can be told apart in the logs.
        Returns True if authentication succeeds.
        """
        if not token or not key:
            return False

        def _try_auth():
            try:
                from .midea_lib.security import LocalSecurity
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(5)
                sock.connect((ip_address, port))
                security = LocalSecurity()
                handshake = security.encode_8370(bytes.fromhex(token), 0x0)
                sock.send(handshake)
                response = sock.recv(256)
                sock.close()
                if len(response) < 72:
                    _LOGGER.debug(
                        "token/key validation failed: device_id=%s label=%s "
                        "reason=response_too_short bytes=%d response=%s",
                        device_id, label, len(response), response.hex(),
                    )
                    return False
                auth_data = response[8:72]
                security.tcp_key(auth_data, bytes.fromhex(key))
                _LOGGER.debug("token/key validation passed: device_id=%s label=%s", device_id, label)
                return True
            except Exception as e:
                _LOGGER.debug("token/key validation error: device_id=%s label=%s error=%s", device_id, label, e)
                return False

        return await self.hass.async_add_executor_job(_try_auth)

    async def _load_cached_token_key(
        self,
        device_id: int,
        device_type: int,
        sn8: str = "",
    ) -> tuple[str, str]:
        """Load cached token/key from local JSON file.

        Tries the sn8-suffixed path first, then falls back to the path without
        sn8. Returns (token, key); values are empty strings if not found.
        """
        def _load():
            candidate_paths = []
            if sn8:
                candidate_paths.append(get_device_json_path(
                    self.hass.config.config_dir, device_id, device_type, sn8
                ))
            candidate_paths.append(get_device_json_path(
                self.hass.config.config_dir, device_id, device_type, ""
            ))
            for json_path in candidate_paths:
                if not json_path.exists():
                    continue
                try:
                    with open(json_path, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                    token = data.get(CONF_TOKEN, "") or ""
                    key = data.get(CONF_KEY, "") or ""
                    if token and key:
                        _LOGGER.debug("cached token/key found: device_id=%s path=%s", device_id, json_path)
                        return token, key
                except (json.JSONDecodeError, OSError) as e:
                    _LOGGER.warning("cached json read failed: path=%s error=%s", json_path, e)
            return "", ""

        return await self.hass.async_add_executor_job(_load)

    async def _acquire_validated_token_key(
        self,
        device_id: int,
        ip_address: str,
        port: int,
        protocol: int,
        udpid: str | None = None,
        device_type: int | None = None,
        sn8: str = "",
    ) -> tuple:
        """Get validated token/key for a device.

        Strategy:
        - Prefer cached token/key from local JSON file (.storage/.../json_files)
          and validate it via TCP handshake before reuse.
        - Fall back to the user's own logged-in cloud (Meiju Cloud /v2, supports
          the real udpid from the broadcast tail for 2023+ new modules).
        - Reuses cached cloud instances across devices (preserves _security state).

        Returns (token, key, source) or ("", "", "manual") on failure.
        """
        is_v3 = protocol == ProtocolVersion.V3
        if not is_v3:
            return "", "", "not_needed"

        # 0) Prefer cached token/key from local JSON file
        if device_type is not None:
            try:
                cached_token, cached_key = await self._load_cached_token_key(
                    device_id, device_type, sn8
                )
                if cached_token and cached_key:
                    if await self._validate_token_key(
                        device_id, ip_address, port, cached_token, cached_key, "local_cache"
                    ):
                        _LOGGER.info(
                            "got token/key from local cache: device_id=%s",
                            device_id,
                        )
                        return cached_token, cached_key, "local_cache"
                    _LOGGER.debug(
                        "cached token/key validation failed, "
                        "falling back to cloud: device_id=%s",
                        device_id,
                    )
            except Exception as e:
                _LOGGER.debug("cached token/key load failed: device_id=%s error=%s", device_id, e)

        # Prefer the user's own cloud (Meiju Cloud /v2, supports real udpid for new modules)
        if self._user_cloud is not None:
            try:
                _LOGGER.debug(
                    "acquiring cloud token: device_id=%s "
                    "udpid=%s source=%s",
                    device_id, udpid or "(derived)",
                    "real_broadcast" if udpid else "derived_fallback",
                )
                keys = await self._user_cloud.get_cloud_keys(device_id, udpid)
                for method, data in keys.items():
                    token = data["token"]
                    key = data["key"]
                    if await self._validate_token_key(
                        device_id, ip_address, port, token, key, f"cloud_method{method}"
                    ):
                        _LOGGER.info(
                            "got token/key from user cloud: "
                            "device_id=%s account=%s method=%d",
                            device_id, self._account, method,
                        )
                        return token, key, f"user:{self._account}"
                _LOGGER.debug("user cloud token/key validation failed: device_id=%s", device_id)
            except Exception as e:
                _LOGGER.debug("user cloud token/key fetch failed: device_id=%s error=%s", device_id, e)

        _LOGGER.warning("no valid token/key found: device_id=%s", device_id)
        return "", "", "manual"

    async def async_step_get_token(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        if self._current_device_index >= len(self._selected_devices):
            await self._cleanup_session()

            if self._devices_data:
                if self._existing_entry:
                    existing_data = dict(self._existing_entry.data)
                    old_device_ids = {d.get(CONF_DEVICE_ID) for d in existing_data.get("devices", [])}

                    existing_data["devices"] = self._devices_data
                    if CONF_ACCOUNT not in existing_data:
                        existing_data[CONF_ACCOUNT] = self._account
                        existing_data[CONF_PASSWORD] = self._password

                    self.hass.config_entries.async_update_entry(
                        self._existing_entry,
                        data=existing_data,
                    )

                    import asyncio

                    async def reload_in_background():
                        try:
                            await self.hass.config_entries.async_reload(self._existing_entry.entry_id)
                            _LOGGER.info("background reload completed")
                        except Exception as e:
                            _LOGGER.error("background reload failed: error=%s", e)

                    asyncio.create_task(reload_in_background())

                    return self.async_abort(reason="devices_added_background")

                first_device_id = self._devices_data[0].get(CONF_DEVICE_ID) if self._devices_data else None
                first_cloud_device = self._cloud_devices.get(first_device_id, {}) if first_device_id else {}
                home_name = first_cloud_device.get("home_name", "")

                return self.async_create_entry(
                    title=f"Midea | {self._account} | {home_name}" if home_name else f"Midea | {self._account}",
                    data={
                        "devices": self._devices_data,
                        CONF_ACCOUNT: self._account,
                        CONF_PASSWORD: self._password,
                        "setup_mode": SETUP_MODE_AUTO,
                    },
                )
            return self.async_abort(reason="no_devices")

        current_device = self._selected_devices[self._current_device_index]
        device_id = current_device[CONF_DEVICE_ID]

        # Cloud devices need no LAN token/key/lua resources or validation
        if current_device.get(CONF_CONNECTION_TYPE) in (
            CONNECTION_TYPE_CLOUD_V2, CONNECTION_TYPE_CLOUD_V1,
        ):
            await _store_cloud_device(self, current_device)
            self._current_device_index += 1
            return await self.async_step_get_token()

        protocol = current_device.get(CONF_PROTOCOL, ProtocolVersion.V3)

        # Ensure protocol has a valid value (V1, V2, or V3), default to V3 if None
        if protocol is None:
            protocol = ProtocolVersion.V3
        is_v3 = protocol == ProtocolVersion.V3

        if user_input is not None:
            lua_file = user_input.get(CONF_LUA_FILE, "")
            token = user_input.get(CONF_TOKEN, "")
            key = user_input.get(CONF_KEY, "")
            device_type = current_device.get(CONF_DEVICE_TYPE)
            sn = current_device.get(CONF_SN, "")
            sn8 = current_device.get(CONF_SN8, "")

            if not lua_file or (is_v3 and (not token or not key)):
                return self._show_token_form(
                    current_device, device_id, protocol, token, key, lua_file,
                    error="Please fill in all required fields" if is_v3 else "Please enter Lua file path"
                )

            from .midea_lib.device import MideaCodec, DeviceController
            lua_common_dir = Path(self.hass.config.config_dir) / LUA_COMMON_PATH
            ip_address = current_device[CONF_IP]

            valid, error_msg = await validate_device(
                self.hass,
                device_id,
                ip_address,
                DEFAULT_PORT,
                token,
                key,
                lua_file,
                protocol,
                sn=sn,
                sn8=sn8,
                device_type=device_type
            )

            if not valid:
                return self._show_token_form(
                    current_device, device_id, protocol, token, key, lua_file,
                    error=error_msg
                )

            device_data = {
                CONF_DEVICE_ID: device_id,
                CONF_IP: current_device[CONF_IP],
                CONF_PORT: DEFAULT_PORT,
                CONF_DEVICE_TYPE: hex(current_device.get(CONF_DEVICE_TYPE)),
                CONF_SN: sn,
                CONF_SN8: sn8,
                CONF_PRODUCT_MODEL: current_device.get(CONF_PRODUCT_MODEL, ""),
                CONF_MODEL_NUMBER: current_device.get(CONF_MODEL_NUMBER, ""),
                CONF_DEVICE_NAME: current_device.get(CONF_DEVICE_NAME, ""),
                CONF_MANUFACTURER_CODE: current_device.get(CONF_MANUFACTURER_CODE, "0000"),
                CONF_CATEGORY: current_device.get(CONF_CATEGORY, ""),
                CONF_BRAND: current_device.get(CONF_BRAND, ""),
                CONF_TOKEN: token if is_v3 else "",
                CONF_KEY: key if is_v3 else "",
                CONF_LUA_FILE: lua_file,
                CONF_PROTOCOL: protocol,
                CONF_HOME_NAME: current_device.get(CONF_HOME_NAME, ""),
                CONF_ROOM_NAME: current_device.get(CONF_ROOM_NAME, ""),
                CONF_CONNECTION_TYPE: CONNECTION_TYPE_LAN,
            }

            existing_index = next(
                (i for i, d in enumerate(self._devices_data) if d.get(CONF_DEVICE_ID) == device_id),
                None
            )
            if existing_index is not None:
                self._devices_data[existing_index] = device_data
            else:
                self._devices_data.append(device_data)

            await self.hass.async_add_executor_job(self._save_device_to_json, device_data)

            self._current_device_index += 1
            return await self.async_step_get_token()

        token = None
        key = None
        lua_file = None

        try:
            ip_address = current_device[CONF_IP]
            token, key, key_source = await self._acquire_validated_token_key(
                device_id, ip_address, DEFAULT_PORT, protocol,
                udpid=current_device.get(CONF_UDPID),
                device_type=current_device.get(CONF_DEVICE_TYPE),
                sn8=current_device.get(CONF_SN8, ""),
            )
            if token and key:
                _LOGGER.info("using token/key: source=%s device_id=%s", key_source, device_id)

            if self._user_cloud:
                cloud_device = self._cloud_devices.get(device_id, {})

                if cloud_device:
                    current_device[CONF_SN] = cloud_device.get("sn") or current_device.get(CONF_SN, "")
                    current_device[CONF_SN8] = cloud_device.get("sn8") or current_device.get(CONF_SN8, "")
                    current_device[CONF_PRODUCT_MODEL] = cloud_device.get("model") or current_device.get(CONF_PRODUCT_MODEL, "")
                    current_device[CONF_MODEL_NUMBER] = cloud_device.get("model_number") or current_device.get(CONF_MODEL_NUMBER, "")
                    current_device[CONF_DEVICE_NAME] = cloud_device.get("name") or current_device.get(CONF_DEVICE_NAME, "")
                    current_device[CONF_MANUFACTURER_CODE] = cloud_device.get("manufacturer_code") or current_device.get(CONF_MANUFACTURER_CODE, "0000")
                    current_device[CONF_CATEGORY] = cloud_device.get("category") or current_device.get(CONF_CATEGORY, "")
                    current_device[CONF_BRAND] = cloud_device.get("brand") or current_device.get(CONF_BRAND, "")
                    current_device[CONF_HOME_NAME] = cloud_device.get("home_name", "")
                    current_device[CONF_ROOM_NAME] = cloud_device.get("room_name", "")

                sn = current_device.get(CONF_SN, "")
                sn8 = current_device.get(CONF_SN8, "")
                model_number = current_device.get(CONF_MODEL_NUMBER)
                device_type = current_device.get(CONF_DEVICE_TYPE)
                manufacturer_code = current_device.get(CONF_MANUFACTURER_CODE, sn[:4] or "0000")

                lua_storage_dir = get_lua_storage_path(self.hass.config.config_dir)
                lua_storage_dir.mkdir(parents=True, exist_ok=True)

                success, downloaded_lua = await download_lua_file(
                    self.hass,
                    self._user_cloud._access_token,
                    sn,
                    device_type,
                    manufacturer_code,
                    model_number
                )

                if success:
                    if sn8:
                        lua_file_path = lua_storage_dir / f"T0x{hex(device_type)[2:].upper()}_{sn8}.lua"
                    else:
                        lua_file_path = lua_storage_dir / f"T0x{hex(device_type)[2:].upper()}.lua"

                    await self.hass.async_add_executor_job(write_file, lua_file_path, downloaded_lua)
                    lua_file = str(lua_file_path)
                    _LOGGER.info("lua file downloaded: path=%s", lua_file)

        except (socket.error, OSError, ValueError, json.JSONDecodeError) as err:
            _LOGGER.error("get token/key or lua failed: error=%s", err)

        device_type = current_device.get(CONF_DEVICE_TYPE)
        sn8 = current_device.get(CONF_SN8, "")
        lua_file_path = get_lua_file_path(self.hass.config.config_dir, device_id, device_type, sn8)

        if not lua_file and lua_file_path.exists():
            lua_file = str(lua_file_path)

        return self._show_token_form(
            current_device, device_id, protocol, token or "", key or "", lua_file or ""
        )

    def _show_token_form(
        self,
        current_device: dict,
        device_id: int,
        protocol: int,
        token: str,
        key: str,
        lua_file: str,
        error: str = ""
    ) -> FlowResult:
        is_v3 = protocol == ProtocolVersion.V3
        unsupported = current_device.get("unsupported_protocol", False)
        device_type = current_device.get(CONF_DEVICE_TYPE)
        sn8 = current_device.get(CONF_SN8, "")
        sn = current_device.get(CONF_SN, "")

        protocol_name = f"V{protocol} 0x0110 (New Protocol)" if unsupported else f"V{protocol}"
        device_name = current_device.get(CONF_DEVICE_NAME, "")
        if not device_name:
            device_name = DEVICE_TYPES.get(device_type, f"Device {device_type}")
        model = current_device.get(CONF_PRODUCT_MODEL, "")
        connection_type = current_device.get(CONF_CONNECTION_TYPE, CONNECTION_TYPE_LAN)
        connection_badge = CONNECTION_TYPE_BADGES.get(connection_type, "")

        if is_v3:
            data_schema = vol.Schema({
                vol.Required(CONF_TOKEN, default=token): str,
                vol.Required(CONF_KEY, default=key): str,
                vol.Required(CONF_LUA_FILE, default=lua_file): str,
            })
        else:
            data_schema = vol.Schema({
                vol.Optional(CONF_TOKEN, default=token): str,
                vol.Optional(CONF_KEY, default=key): str,
                vol.Required(CONF_LUA_FILE, default=lua_file): str,
            })

        return self.async_show_form(
            step_id="get_token",
            data_schema=data_schema,
            errors={"base": "lua_error"} if error else None,
            description_placeholders={
                "device_name": device_name,
                "device_model": model if model else "Unknown",
                "device_id": str(device_id),
                "ip_address": current_device[CONF_IP],
                "sn": sn if sn else "Unknown",
                "sn8": sn8 if sn8 else "Unknown",
                "protocol_version": protocol_name,
                "connection_type": connection_badge or connection_type,
                "error": f"\n{error}" if error else "",
                "progress": f"({self._current_device_index + 1}/{len(self._selected_devices)})",
                "token_required": "Required" if is_v3 else "Optional (Not needed for V1/V2)",
                "key_required": "Required" if is_v3 else "Optional (Not needed for V1/V2)",
                "unsupported_protocol": "\n\n[Warning] This device uses a protocol variant (0x0110) that is not yet supported. TCP communication will fail. You may skip this device." if unsupported else "",
            },
        )

    async def _download_common_lua_files(
        self, storage_dir: Path
    ) -> bool:
        try:
            storage_dir.mkdir(parents=True, exist_ok=True)

            cjson_path, bit_path, cjson_lua, bit_lua = await self.hass.async_add_executor_job(
                ensure_lua_files, str(storage_dir)
            )

            files_to_check = [
                (Path(cjson_path), cjson_lua),
                (Path(bit_path), bit_lua),
            ]

            for file_path, content in files_to_check:
                if file_path.exists():
                    _LOGGER.debug("common lua file already exists: path=%s", file_path)
                    continue

                success = await self.hass.async_add_executor_job(
                    write_file, file_path, content
                )
                if success:
                    _LOGGER.info("common lua file created: name=%s", file_path.name)

            return True
        except OSError as err:
            _LOGGER.error("common lua files creation failed: error=%s", err)
            return False

    @staticmethod
    @callback
    def async_get_options_flow(
        config_entry: config_entries.ConfigEntry,
    ) -> config_entries.OptionsFlow:
        return MideaSmartHomeOptionsFlowHandler(config_entry)


class MideaSmartHomeOptionsFlowHandler(config_entries.OptionsFlow):
    def __init__(self, config_entry: config_entries.ConfigEntry):
        self._config_entry = config_entry
        self._account = config_entry.data.get(CONF_ACCOUNT, "")
        self._password = config_entry.data.get(CONF_PASSWORD, "")
        self._discovered_devices: dict = {}
        self._selected_devices: list = []
        self._current_device_index: int = 0
        self._devices_data: list = list(config_entry.data.get("devices", []))
        self._scan_address: str = "auto"
        self._scan_mode: str = "broadcast"
        self._session: ClientSession = None
        self._user_cloud = None
        self._cloud_devices: dict = {}
        self._supported_devices: dict = {}
        self._unsupported_devices: dict = {}
        self._pending_devices: dict = {}
        self._hybrid: bool = True
        self._configured_device_ids: set = set()
        self._already_added_count: int = 0

    async def _validate_token_key(
        self,
        device_id: int,
        ip_address: str,
        port: int,
        token: str,
        key: str,
        label: str = "",
    ) -> bool:
        """Validate token/key by attempting V3 authentication handshake.

        ``label`` identifies the token source (e.g. local_cache / cloud_method1)
        so repeated failures can be told apart in the logs.
        Returns True if authentication succeeds.
        """
        if not token or not key:
            return False

        def _try_auth():
            try:
                from .midea_lib.security import LocalSecurity
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(5)
                sock.connect((ip_address, port))
                security = LocalSecurity()
                handshake = security.encode_8370(bytes.fromhex(token), 0x0)
                sock.send(handshake)
                response = sock.recv(256)
                sock.close()
                if len(response) < 72:
                    _LOGGER.debug(
                        "token/key validation failed: device_id=%s label=%s "
                        "reason=response_too_short bytes=%d response=%s",
                        device_id, label, len(response), response.hex(),
                    )
                    return False
                auth_data = response[8:72]
                security.tcp_key(auth_data, bytes.fromhex(key))
                _LOGGER.debug("token/key validation passed: device_id=%s label=%s", device_id, label)
                return True
            except Exception as e:
                _LOGGER.debug("token/key validation error: device_id=%s label=%s error=%s", device_id, label, e)
                return False

        return await self.hass.async_add_executor_job(_try_auth)

    async def _load_cached_token_key(
        self,
        device_id: int,
        device_type: int,
        sn8: str = "",
    ) -> tuple[str, str]:
        """Load cached token/key from local JSON file.

        Tries the sn8-suffixed path first, then falls back to the path without
        sn8. Returns (token, key); values are empty strings if not found.
        """
        def _load():
            candidate_paths = []
            if sn8:
                candidate_paths.append(get_device_json_path(
                    self.hass.config.config_dir, device_id, device_type, sn8
                ))
            candidate_paths.append(get_device_json_path(
                self.hass.config.config_dir, device_id, device_type, ""
            ))
            for json_path in candidate_paths:
                if not json_path.exists():
                    continue
                try:
                    with open(json_path, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                    token = data.get(CONF_TOKEN, "") or ""
                    key = data.get(CONF_KEY, "") or ""
                    if token and key:
                        _LOGGER.debug("cached token/key found: device_id=%s path=%s", device_id, json_path)
                        return token, key
                except (json.JSONDecodeError, OSError) as e:
                    _LOGGER.warning("cached json read failed: path=%s error=%s", json_path, e)
            return "", ""

        return await self.hass.async_add_executor_job(_load)

    async def _acquire_validated_token_key(
        self,
        device_id: int,
        ip_address: str,
        port: int,
        protocol: int,
        udpid: str | None = None,
        device_type: int | None = None,
        sn8: str = "",
    ) -> tuple:
        """Get validated token/key for a device.

        Strategy:
        - Prefer cached token/key from local JSON file (.storage/.../json_files)
          and validate it via TCP handshake before reuse.
        - Fall back to the user's own logged-in cloud (Meiju Cloud /v2, supports
          the real udpid from the broadcast tail for 2023+ new modules).
        - Reuses cached cloud instances across devices (preserves _security state).

        Returns (token, key, source) or ("", "", "manual") on failure.
        """
        is_v3 = protocol == ProtocolVersion.V3
        if not is_v3:
            return "", "", "not_needed"

        # 0) Prefer cached token/key from local JSON file
        if device_type is not None:
            try:
                cached_token, cached_key = await self._load_cached_token_key(
                    device_id, device_type, sn8
                )
                if cached_token and cached_key:
                    if await self._validate_token_key(
                        device_id, ip_address, port, cached_token, cached_key, "local_cache"
                    ):
                        _LOGGER.info(
                            "got token/key from local cache: device_id=%s",
                            device_id,
                        )
                        return cached_token, cached_key, "local_cache"
                    _LOGGER.debug(
                        "cached token/key validation failed, "
                        "falling back to cloud: device_id=%s",
                        device_id,
                    )
            except Exception as e:
                _LOGGER.debug("cached token/key load failed: device_id=%s error=%s", device_id, e)

        # Prefer the user's own cloud (Meiju Cloud /v2, supports real udpid for new modules)
        if self._user_cloud is not None:
            try:
                _LOGGER.debug(
                    "acquiring cloud token: device_id=%s "
                    "udpid=%s source=%s",
                    device_id, udpid or "(derived)",
                    "real_broadcast" if udpid else "derived_fallback",
                )
                keys = await self._user_cloud.get_cloud_keys(device_id, udpid)
                for method, data in keys.items():
                    token = data["token"]
                    key = data["key"]
                    if await self._validate_token_key(
                        device_id, ip_address, port, token, key, f"cloud_method{method}"
                    ):
                        _LOGGER.info(
                            "got token/key from user cloud: "
                            "device_id=%s account=%s method=%d",
                            device_id, self._account, method,
                        )
                        return token, key, f"user:{self._account}"
                _LOGGER.debug("user cloud token/key validation failed: device_id=%s", device_id)
            except Exception as e:
                _LOGGER.debug("user cloud token/key fetch failed: device_id=%s error=%s", device_id, e)

        _LOGGER.warning("no valid token/key found: device_id=%s", device_id)
        return "", "", "manual"

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        return self.async_show_menu(
            step_id="init",
            menu_options=["add_device_local", "add_device_auto", "add_device_manual", "update_account", "sync_cloud", "backup_config", "fetch_diagnostics", "clear_cache", "configure_polling", "configure_notifications", "configure_update_check", "configure_cloud_stats"],
        )

    async def async_step_add_device_local(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """LAN-only mode: keep the original local-only behaviour."""
        self._hybrid = False
        return await self._async_add_device_auto(user_input)

    async def async_step_add_device_auto(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Hybrid mode: probe LAN > cloud_v1 > cloud_v2."""
        self._hybrid = True
        return await self._async_add_device_auto(user_input)

    async def _async_add_device_auto(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        if user_input is not None:
            scan_address = user_input.get("scan_address", "auto")
            self._scan_address = scan_address
            self._scan_mode = user_input.get("scan_mode", "broadcast")

            account = str(user_input.get(CONF_ACCOUNT, "") or "").strip()
            password = str(user_input.get(CONF_PASSWORD, "") or "").strip()
            if account and password:
                self._account = account
                self._password = password

            # Validate the current account/password via cloud login before
            # scanning, so a wrong/expired credential is reported instead of
            # silently continuing without cloud resources.
            error_key = await self._login_for_auto_add()
            if error_key:
                return self._show_add_device_auto_form(error_key=error_key)

            return await self._discover_devices(scan_address, self._scan_mode)

        return self._show_add_device_auto_form()

    def _show_add_device_auto_form(self, error_key: str = "") -> FlowResult:
        """Render the options auto-add form.

        Account/password are prefilled with the stored credentials so the user
        can confirm or correct them; values are kept when re-shown after a
        cloud login failure.
        """
        schema = vol.Schema({
            vol.Required(
                CONF_ACCOUNT, description={"suggested_value": self._account}
            ): str,
            vol.Required(
                CONF_PASSWORD, description={"suggested_value": self._password}
            ): str,
            vol.Optional(
                "scan_address",
                default=self._scan_address or "auto",
                description={"suggested_value": self._scan_address or "auto"},
            ): str,
            vol.Optional(
                "scan_mode", default=self._scan_mode or "broadcast"
            ): SelectSelector(
                SelectSelectorConfig(
                    options=["broadcast", "unicast"],
                    translation_key="scan_mode",
                    mode=SelectSelectorMode.DROPDOWN,
                )
            ),
        })
        return self.async_show_form(
            step_id="add_device_auto" if self._hybrid else "add_device_local",
            data_schema=schema,
            errors={"base": error_key} if error_key else None,
        )

    async def _login_for_auto_add(self) -> str | None:
        """Log in to Meiju Cloud for auto-add.

        Returns ``None`` on success (session/cloud prepared), or a translated
        error key when the current account/password is missing or rejected.
        """
        if not (self._account and self._password):
            return "no_account_password"

        shared_client = _shared_cloud_client(self.hass, self._account)
        if shared_client is not None and getattr(shared_client, "_access_token", None):
            _LOGGER.info(
                "reuse shared cloud client: account=%s", self._account
            )
            self._user_cloud = shared_client
            self._cloud_devices = await self._user_cloud.list_appliances(home_id=None) or {}
            lua_common_dir = get_lua_common_path(self.hass.config.config_dir)
            await self._download_common_lua_files(lua_common_dir)
            return None

        if self._session is None:
            self._session = ClientSession()

        try:
            from .midea_lib.cloud import get_midea_cloud

            self._user_cloud = get_midea_cloud(
                cloud_name="Meiju Cloud",
                session=self._session,
                account=self._account,
                password=self._password,
            )

            try:
                login_ok = await self._user_cloud.login()
            except CloudLoginError as err:
                _LOGGER.warning("add_device_auto login failed: error=%s", err)
                await self._cleanup_session()
                self._user_cloud = None
                return err.error_key

            if not login_ok:
                _LOGGER.warning("add_device_auto login failed: reason=no_response")
                await self._cleanup_session()
                self._user_cloud = None
                return "cannot_connect"

            _LOGGER.info("add_device_auto login success: account=%s", self._account)
            self._cloud_devices = await self._user_cloud.list_appliances(home_id=None) or {}
            _LOGGER.debug("cloud devices listed: count=%d", len(self._cloud_devices))

            lua_common_dir = get_lua_common_path(self.hass.config.config_dir)
            await self._download_common_lua_files(lua_common_dir)
            return None
        except (json.JSONDecodeError, OSError) as err:
            _LOGGER.error("add_device_auto cloud setup failed: error=%s", err)
            await self._cleanup_session()
            self._user_cloud = None
            return "cannot_connect"

    async def async_step_add_device_manual(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Manual mode step 1 (options flow): local network scan, no cloud."""
        if user_input is not None:
            scan_address = user_input.get("scan_address", "auto")
            self._scan_mode = user_input.get("scan_mode", "broadcast")
            return await self._manual_discover_devices(scan_address, self._scan_mode)

        return self.async_show_form(
            step_id="add_device_manual",
            data_schema=_SCAN_FORM_SCHEMA,
        )

    async def _manual_discover_devices(
        self, scan_address: str = "auto", scan_mode: str = "broadcast"
    ) -> FlowResult:
        """Discover devices locally for manual mode (no cloud login)."""
        self._discovered_devices = await _async_discover_devices(
            self.hass, scan_address, scan_mode
        )

        existing_device_ids = _get_configured_device_ids(self.hass) | {
            d.get(CONF_DEVICE_ID) for d in self._devices_data
        }
        self._discovered_devices = {
            did: info for did, info in self._discovered_devices.items()
            if did not in existing_device_ids
        }

        if not self._discovered_devices:
            return await self.async_step_manual_direct_entry_option()

        return await self.async_step_manual_scan_option()

    async def async_step_manual_scan_option(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Show the post-scan menu (must exist as a real step for menu validation)."""
        return self.async_show_menu(
            step_id="manual_scan_option",
            menu_options=["manual_select_device_option", "manual_direct_entry_option"],
            description_placeholders={
                "device_count": str(len(self._discovered_devices)),
            },
        )

    async def async_step_manual_select_device_option(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        if user_input is not None:
            selected = [int(did) for did in user_input.get("devices", [])]
            if selected:
                self._selected_devices = [
                    self._discovered_devices[did] for did in selected
                ]
                self._current_device_index = 0
                return await self.async_step_manual_device_option()

        options = _build_manual_device_selector_options(self._discovered_devices)
        return self.async_show_form(
            step_id="manual_select_device_option",
            data_schema=vol.Schema({
                vol.Required(
                    "devices",
                    description={"suggested_value": list(options.keys())},
                ): cv.multi_select(options),
            }),
        )

    async def async_step_manual_direct_entry_option(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Direct manual entry for devices that cannot be discovered."""
        self._selected_devices = [{}]
        self._current_device_index = 0
        return await self.async_step_manual_device_option()

    async def async_step_manual_device_option(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Manual mode (options flow): per-device form with prefilled info."""
        if self._current_device_index >= len(self._selected_devices):
            return await self.async_step_manual_device_added_option()

        current_device = self._selected_devices[self._current_device_index]
        errors: dict[str, str] = {}

        if user_input is not None:
            errors = await _process_manual_device(self, user_input)
            if errors is None:
                self._current_device_index += 1
                return await self.async_step_manual_device_option()

        prefill = await _manual_device_prefill(self, current_device)
        if user_input is not None:
            _apply_manual_user_input(prefill, user_input)

        return self.async_show_form(
            step_id="manual_device_option",
            data_schema=_build_manual_device_schema(**prefill),
            errors=errors or None,
            description_placeholders={
                "progress": f"({self._current_device_index + 1}/{len(self._selected_devices)})",
            },
        )

    async def async_step_manual_device_added_option(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        return self.async_show_menu(
            step_id="manual_device_added_option",
            menu_options=["add_device_manual", "manual_finish_option"],
            description_placeholders={
                "device_count": str(len(self._devices_data)),
            },
        )

    async def async_step_manual_finish_option(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        await self._cleanup_session()

        if self._devices_data:
            new_data = dict(self._config_entry.data)
            new_data["devices"] = self._devices_data

            self.hass.config_entries.async_update_entry(
                self._config_entry,
                data=new_data,
            )

            import asyncio

            async def reload_in_background():
                try:
                    await self.hass.config_entries.async_reload(self._config_entry.entry_id)
                    _LOGGER.info("background reload completed")
                except Exception as e:
                    _LOGGER.error("background reload failed: error=%s", e)

            asyncio.create_task(reload_in_background())

            return self.async_create_entry(title="", data={})
        return self.async_abort(reason="no_devices")

    async def _discover_devices(
        self, scan_address: str = "auto", scan_mode: str = "broadcast"
    ) -> FlowResult:
        self._discovered_devices = await _async_discover_devices(
            self.hass, scan_address, scan_mode
        )

        if not self._discovered_devices and not self._hybrid:
            return self.async_show_form(
                step_id="add_device_auto",
                errors={"base": "no_devices_found"},
            )

        existing_device_ids = {d.get(CONF_DEVICE_ID) for d in self._devices_data}
        self._configured_device_ids = existing_device_ids
        discovered_count = len(self._discovered_devices)
        self._discovered_devices = {
            did: info for did, info in self._discovered_devices.items()
            if did not in existing_device_ids
        }
        self._already_added_count = discovered_count - len(self._discovered_devices)

        if not self._discovered_devices and not self._hybrid:
            return self.async_show_form(
                step_id="add_device_auto",
                errors={"base": "all_devices_added"},
            )

        if self._user_cloud is None:
            shared_client = _shared_cloud_client(self.hass, self._account)
            if shared_client is not None and getattr(shared_client, "_access_token", None):
                _LOGGER.info(
                    "reuse shared cloud client: account=%s", self._account
                )
                self._user_cloud = shared_client
                self._cloud_devices = await self._user_cloud.list_appliances(home_id=None) or {}

        if self._session is None and self._user_cloud is None:
            self._session = ClientSession()

            try:
                from .midea_lib.cloud import get_midea_cloud

                if self._account and self._password:
                    self._user_cloud = get_midea_cloud(
                        cloud_name="Meiju Cloud",
                        session=self._session,
                        account=self._account,
                        password=self._password,
                    )

                    try:
                        cloud_login_ok = await self._user_cloud.login()
                    except CloudLoginError as err:
                        _LOGGER.warning("cloud login failed: error=%s", err)
                        cloud_login_ok = False

                    if cloud_login_ok:
                        _LOGGER.info("cloud login success: account=%s", self._account)
                        self._cloud_devices = await self._user_cloud.list_appliances(home_id=None) or {}
                        _LOGGER.debug("cloud devices listed: count=%d", len(self._cloud_devices))

                lua_common_dir = get_lua_common_path(self.hass.config.config_dir)
                await self._download_common_lua_files(lua_common_dir)

            except (json.JSONDecodeError, OSError) as err:
                _LOGGER.error("cloud login setup failed: error=%s", err)
                await self._cleanup_session()

        # Hybrid mode also offers account-bound devices the LAN scan missed.
        if self._hybrid:
            await _merge_cloud_only_devices(self)
        if not self._discovered_devices:
            return self.async_show_form(
                step_id="add_device_auto",
                errors={
                    "base": (
                        "all_devices_added"
                        if self._already_added_count
                        else "no_devices_found"
                    )
                },
            )

        return await self.async_step_select_device_option()

    async def async_step_select_device_option(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        (
            self._supported_devices,
            self._unsupported_devices,
            self._pending_devices,
        ) = await _classify_discovered_devices(self)

        return self.async_show_menu(
            step_id="select_device_option",
            menu_options=["select_device_continue_option", "select_device_rescan_option"],
            description_placeholders={
                "device_count": str(len(self._supported_devices)),
            },
        )

    async def async_step_select_device_continue_option(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        options = await _build_device_selector_options(self)
        if user_input is not None:
            allowed = set(self._supported_devices)
            selected = [
                did for did in user_input.get("devices", [])
                if int(did) in allowed
            ]
            if selected:
                self._selected_devices = [
                    self._supported_devices.get(int(did)) or self._discovered_devices[int(did)]
                    for did in selected
                ]
                self._current_device_index = 0
                return await self.async_step_get_token_option()
            if not options:
                return self.async_abort(reason="no_devices")

        # Without addable devices there is nothing to select: show only the
        # description (offline / unsupported notices) instead of an empty
        # multi-select field.
        data_schema = None
        if options:
            data_schema = vol.Schema({
                vol.Required(
                    "devices",
                    description={"suggested_value": list(options)},
                ): cv.multi_select(options),
            })
        return self.async_show_form(
            step_id="select_device_continue_option",
            data_schema=data_schema,
            description_placeholders={
                "pending_notice": await _build_pending_notice(
                    self.hass, self._pending_devices, self._cloud_devices,
                ),
                "unsupported_list": await _build_unsupported_list(
                    self.hass, self._discovered_devices, self._unsupported_devices,
                    self._cloud_devices,
                ),
                "already_added_notice": await _build_already_added_notice(
                    self.hass, self._already_added_count,
                ),
            },
        )

    async def async_step_select_device_rescan_option(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        return await self._discover_devices(scan_mode=self._scan_mode)

    async def async_step_get_token_option(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        if self._current_device_index >= len(self._selected_devices):
            await self._cleanup_session()

            if self._devices_data:
                new_data = dict(self._config_entry.data)
                old_device_ids = {d.get(CONF_DEVICE_ID) for d in new_data.get("devices", [])}

                new_data["devices"] = self._devices_data
                self.hass.config_entries.async_update_entry(
                    self._config_entry,
                    data=new_data,
                )

                import asyncio

                async def reload_in_background():
                    try:
                        await self.hass.config_entries.async_reload(self._config_entry.entry_id)
                        _LOGGER.info("background reload completed")
                    except Exception as e:
                        _LOGGER.error("background reload failed: error=%s", e)

                asyncio.create_task(reload_in_background())

                return self.async_create_entry(title="", data={})
            return self.async_abort(reason="no_devices")

        current_device = self._selected_devices[self._current_device_index]
        device_id = current_device[CONF_DEVICE_ID]

        # Cloud devices need no LAN token/key/lua resources or validation
        if current_device.get(CONF_CONNECTION_TYPE) in (
            CONNECTION_TYPE_CLOUD_V2, CONNECTION_TYPE_CLOUD_V1,
        ):
            await _store_cloud_device(self, current_device)
            self._current_device_index += 1
            return await self.async_step_get_token_option()

        protocol = current_device.get(CONF_PROTOCOL, ProtocolVersion.V3)

        if protocol is None:
            protocol = ProtocolVersion.V3
        is_v3 = protocol == ProtocolVersion.V3

        if user_input is not None:
            lua_file = user_input.get(CONF_LUA_FILE, "")
            token = user_input.get(CONF_TOKEN, "")
            key = user_input.get(CONF_KEY, "")
            device_type = current_device.get(CONF_DEVICE_TYPE)
            sn = current_device.get(CONF_SN, "")
            sn8 = current_device.get(CONF_SN8, "")

            if not lua_file or (is_v3 and (not token or not key)):
                return self._show_token_form_option(
                    current_device, device_id, protocol, token, key, lua_file,
                    error="Please fill in all required fields" if is_v3 else "Please enter Lua file path"
                )

            from .midea_lib.device import MideaCodec, DeviceController
            lua_common_dir = Path(self.hass.config.config_dir) / LUA_COMMON_PATH
            ip_address = current_device[CONF_IP]

            valid, error_msg = await validate_device(
                self.hass,
                device_id,
                ip_address,
                DEFAULT_PORT,
                token,
                key,
                lua_file,
                protocol,
                sn=sn,
                sn8=sn8,
                device_type=device_type
            )

            if not valid:
                return self._show_token_form_option(
                    current_device, device_id, protocol, token, key, lua_file,
                    error=error_msg
                )

            device_data = {
                CONF_DEVICE_ID: device_id,
                CONF_IP: current_device[CONF_IP],
                CONF_PORT: DEFAULT_PORT,
                CONF_DEVICE_TYPE: hex(current_device.get(CONF_DEVICE_TYPE)),
                CONF_SN: sn,
                CONF_SN8: sn8,
                CONF_PRODUCT_MODEL: current_device.get(CONF_PRODUCT_MODEL, ""),
                CONF_MODEL_NUMBER: current_device.get(CONF_MODEL_NUMBER, ""),
                CONF_DEVICE_NAME: current_device.get(CONF_DEVICE_NAME, ""),
                CONF_MANUFACTURER_CODE: current_device.get(CONF_MANUFACTURER_CODE, "0000"),
                CONF_CATEGORY: current_device.get(CONF_CATEGORY, ""),
                CONF_BRAND: current_device.get(CONF_BRAND, ""),
                CONF_TOKEN: token if is_v3 else "",
                CONF_KEY: key if is_v3 else "",
                CONF_LUA_FILE: lua_file,
                CONF_PROTOCOL: protocol,
                CONF_HOME_NAME: current_device.get(CONF_HOME_NAME, ""),
                CONF_ROOM_NAME: current_device.get(CONF_ROOM_NAME, ""),
                CONF_CONNECTION_TYPE: CONNECTION_TYPE_LAN,
            }

            existing_index = next(
                (i for i, d in enumerate(self._devices_data) if d.get(CONF_DEVICE_ID) == device_id),
                None
            )
            if existing_index is not None:
                self._devices_data[existing_index] = device_data
            else:
                self._devices_data.append(device_data)

            await self.hass.async_add_executor_job(self._save_device_to_json, device_data)

            self._current_device_index += 1
            return await self.async_step_get_token_option()

        token = None
        key = None
        lua_file = None

        try:
            ip_address = current_device[CONF_IP]
            token, key, key_source = await self._acquire_validated_token_key(
                device_id, ip_address, DEFAULT_PORT, protocol,
                udpid=current_device.get(CONF_UDPID),
                device_type=current_device.get(CONF_DEVICE_TYPE),
                sn8=current_device.get(CONF_SN8, ""),
            )
            if token and key:
                _LOGGER.info("using token/key: source=%s device_id=%s", key_source, device_id)

            if self._user_cloud:
                cloud_device = self._cloud_devices.get(device_id, {})

                if cloud_device:
                    current_device[CONF_SN] = cloud_device.get("sn") or current_device.get(CONF_SN, "")
                    current_device[CONF_SN8] = cloud_device.get("sn8") or current_device.get(CONF_SN8, "")
                    current_device[CONF_PRODUCT_MODEL] = cloud_device.get("model") or current_device.get(CONF_PRODUCT_MODEL, "")
                    current_device[CONF_MODEL_NUMBER] = cloud_device.get("model_number") or current_device.get(CONF_MODEL_NUMBER, "")
                    current_device[CONF_DEVICE_NAME] = cloud_device.get("name") or current_device.get(CONF_DEVICE_NAME, "")
                    current_device[CONF_MANUFACTURER_CODE] = cloud_device.get("manufacturer_code") or current_device.get(CONF_MANUFACTURER_CODE, "0000")
                    current_device[CONF_CATEGORY] = cloud_device.get("category") or current_device.get(CONF_CATEGORY, "")
                    current_device[CONF_BRAND] = cloud_device.get("brand") or current_device.get(CONF_BRAND, "")

                sn = current_device.get(CONF_SN, "")
                sn8 = current_device.get(CONF_SN8, "")
                model_number = current_device.get(CONF_MODEL_NUMBER)
                device_type = current_device.get(CONF_DEVICE_TYPE)
                manufacturer_code = current_device.get(CONF_MANUFACTURER_CODE, sn[:4] or "0000")

                lua_storage_dir = get_lua_storage_path(self.hass.config.config_dir)
                lua_storage_dir.mkdir(parents=True, exist_ok=True)

                success, downloaded_lua = await download_lua_file(
                    self.hass,
                    self._user_cloud._access_token,
                    sn,
                    device_type,
                    manufacturer_code,
                    model_number
                )

                if success:
                    if sn8:
                        lua_file_path = lua_storage_dir / f"T0x{hex(device_type)[2:].upper()}_{sn8}.lua"
                    else:
                        lua_file_path = lua_storage_dir / f"T0x{hex(device_type)[2:].upper()}.lua"

                    await self.hass.async_add_executor_job(write_file, lua_file_path, downloaded_lua)
                    lua_file = str(lua_file_path)
                    _LOGGER.info("lua file downloaded: path=%s", lua_file)

        except (socket.error, OSError, ValueError, json.JSONDecodeError) as err:
            _LOGGER.error("get token/key or lua failed: error=%s", err)

        device_type = current_device.get(CONF_DEVICE_TYPE)
        sn8 = current_device.get(CONF_SN8, "")
        lua_file_path = get_lua_file_path(self.hass.config.config_dir, device_id, device_type, sn8)

        if not lua_file and lua_file_path.exists():
            lua_file = str(lua_file_path)

        return self._show_token_form_option(
            current_device, device_id, protocol, token or "", key or "", lua_file or ""
        )

    def _show_token_form_option(
        self,
        current_device: dict,
        device_id: int,
        protocol: int,
        token: str,
        key: str,
        lua_file: str,
        error: str = ""
    ) -> FlowResult:
        is_v3 = protocol == ProtocolVersion.V3
        unsupported = current_device.get("unsupported_protocol", False)
        device_type = current_device.get(CONF_DEVICE_TYPE)
        sn8 = current_device.get(CONF_SN8, "")
        sn = current_device.get(CONF_SN, "")

        protocol_name = f"V{protocol} 0x0110 (New Protocol)" if unsupported else f"V{protocol}"
        device_name = current_device.get(CONF_DEVICE_NAME, "")
        if not device_name:
            device_name = DEVICE_TYPES.get(device_type, f"Device {device_type}")
        model = current_device.get(CONF_PRODUCT_MODEL, "")
        connection_type = current_device.get(CONF_CONNECTION_TYPE, CONNECTION_TYPE_LAN)
        connection_badge = CONNECTION_TYPE_BADGES.get(connection_type, "")

        if is_v3:
            data_schema = vol.Schema({
                vol.Required(CONF_TOKEN, default=token): str,
                vol.Required(CONF_KEY, default=key): str,
                vol.Required(CONF_LUA_FILE, default=lua_file): str,
            })
        else:
            data_schema = vol.Schema({
                vol.Optional(CONF_TOKEN, default=token): str,
                vol.Optional(CONF_KEY, default=key): str,
                vol.Required(CONF_LUA_FILE, default=lua_file): str,
            })

        return self.async_show_form(
            step_id="get_token_option",
            data_schema=data_schema,
            errors={"base": "lua_error"} if error else None,
            description_placeholders={
                "device_name": device_name,
                "device_model": model if model else "Unknown",
                "device_id": str(device_id),
                "ip_address": current_device[CONF_IP],
                "sn": sn if sn else "Unknown",
                "sn8": sn8 if sn8 else "Unknown",
                "protocol_version": protocol_name,
                "connection_type": connection_badge or connection_type,
                "error": f"\n{error}" if error else "",
                "progress": f"({self._current_device_index + 1}/{len(self._selected_devices)})",
                "token_required": "Required" if is_v3 else "Optional (Not needed for V1/V2)",
                "key_required": "Required" if is_v3 else "Optional (Not needed for V1/V2)",
                "unsupported_protocol": "\n\n[Warning] This device uses a protocol variant (0x0110) that is not yet supported. TCP communication will fail. You may skip this device." if unsupported else "",
            },
        )

    async def _cleanup_session(self):
        if self._session:
            await self._session.close()
            self._session = None

    def _save_device_to_json(self, device_data: dict):
        try:
            json_dir = get_json_files_path(self.hass.config.config_dir)
            json_dir.mkdir(parents=True, exist_ok=True)

            device_id = device_data.get(CONF_DEVICE_ID)
            device_type_str = device_data.get(CONF_DEVICE_TYPE)
            sn8 = device_data.get(CONF_SN8, "")

            if not device_id or not device_type_str:
                return

            try:
                device_type = int(device_type_str, 16)
            except ValueError:
                _LOGGER.error("invalid device type format: value=%s", device_type_str)
                return

            json_path = get_device_json_path(self.hass.config.config_dir, device_id, device_type, sn8)

            existing_data = {}
            if json_path.exists():
                try:
                    with open(json_path, 'r', encoding='utf-8') as f:
                        existing_data = json.load(f)
                except (json.JSONDecodeError, OSError) as e:
                    _LOGGER.error("existing json read failed: error=%s", e)

            existing_data.update(device_data)

            with open(json_path, 'w', encoding='utf-8') as f:
                json.dump(existing_data, f, indent=2, ensure_ascii=False)

            _LOGGER.info("device data saved: path=%s", json_path)
        except (json.JSONEncodeError, OSError) as e:
            _LOGGER.error("device data save failed: error=%s", e)

    async def _download_common_lua_files(
        self, storage_dir: Path
    ) -> bool:
        try:
            storage_dir.mkdir(parents=True, exist_ok=True)

            cjson_path, bit_path, cjson_lua, bit_lua = await self.hass.async_add_executor_job(
                ensure_lua_files, str(storage_dir)
            )

            files_to_check = [
                (Path(cjson_path), cjson_lua),
                (Path(bit_path), bit_lua),
            ]

            for file_path, content in files_to_check:
                if file_path.exists():
                    _LOGGER.debug("common lua file already exists: path=%s", file_path)
                    continue

                success = await self.hass.async_add_executor_job(
                    write_file, file_path, content
                )
                if success:
                    _LOGGER.info("common lua file created: name=%s", file_path.name)

            return True
        except OSError as err:
            _LOGGER.error("common lua files creation failed: error=%s", err)
            return False

    async def async_step_update_account(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        if user_input is not None:
            new_account = str(user_input.get(CONF_ACCOUNT, "") or "").strip()
            new_password = str(user_input.get(CONF_PASSWORD, "") or "").strip()

            if not new_account or not new_password:
                return self._show_update_account_form(
                    new_account, new_password, error_key="no_account_password"
                )

            # Validate credentials via cloud login only when they actually
            # changed; otherwise we would block saving on every reopen.
            credentials_changed = (
                new_account != self._account or new_password != self._password
            )
            if credentials_changed:
                session = ClientSession()
                try:
                    from .midea_lib.cloud import get_midea_cloud

                    cloud = get_midea_cloud(
                        cloud_name="Meiju Cloud",
                        session=session,
                        account=new_account,
                        password=new_password,
                    )
                    try:
                        login_ok = await cloud.login()
                    except CloudLoginError as err:
                        _LOGGER.warning(
                            "update_account login failed: error=%s", err
                        )
                        return self._show_update_account_form(
                            new_account, new_password, error_key=err.error_key
                        )
                    if not login_ok:
                        _LOGGER.warning(
                            "update_account login failed: reason=no_response"
                        )
                        return self._show_update_account_form(
                            new_account, new_password, error_key="cannot_connect"
                        )
                except Exception as err:
                    _LOGGER.error(
                        "update_account cloud setup failed: error=%s", err
                    )
                    return self._show_update_account_form(
                        new_account, new_password, error_key="cannot_connect"
                    )
                finally:
                    await session.close()

            new_data = dict(self._config_entry.data)
            new_data[CONF_ACCOUNT] = new_account
            new_data[CONF_PASSWORD] = new_password

            # Keep in-memory copy in sync so subsequent options steps (sync_cloud,
            # add_device_auto, ...) use the refreshed credentials.
            self._account = new_account
            self._password = new_password

            self.hass.config_entries.async_update_entry(
                self._config_entry,
                data=new_data,
            )
            return self.async_create_entry(title="", data={})

        return self._show_update_account_form(self._account, self._password)

    def _show_update_account_form(
        self,
        account: str = "",
        password: str = "",
        error_key: str = "",
    ) -> FlowResult:
        return self.async_show_form(
            step_id="update_account",
            data_schema=vol.Schema({
                vol.Optional(
                    CONF_ACCOUNT,
                    default=account,
                ): str,
                vol.Optional(
                    CONF_PASSWORD,
                    default=password,
                ): str,
            }),
            errors={"base": error_key} if error_key else None,
        )

    async def async_step_sync_cloud(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        if user_input is not None:
            new_data = dict(self._config_entry.data)

            if not self._account or not self._password:
                return self.async_show_form(
                    step_id="sync_cloud",
                    errors={"base": "no_account_password"},
                )

            devices = new_data.get("devices", [])
            devices, home_name = await self._refresh_cloud_device_info(devices)
            new_data["devices"] = devices
            new_title = f"Midea | {self._account} | {home_name}" if home_name else f"Midea | {self._account}"
            self.hass.config_entries.async_update_entry(
                self._config_entry,
                title=new_title,
                data=new_data,
            )
            await self.hass.config_entries.async_reload(self._config_entry.entry_id)
            return self.async_create_entry(title="", data={})

        return self.async_show_form(
            step_id="sync_cloud",
        )

    async def async_step_backup_config(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Build a zip of the local json_files and expose its download URL.

        The zip is written under config/www so it is served as a static file
        via the /local/ path. The fully-qualified absolute download URL is
        displayed directly in the form so the user can copy it and paste it
        into any browser tab to start the download.
        """
        if user_input is not None:
            return self.async_create_entry(title="", data={})

        # Build the archive and count files in the executor (blocking I/O must
        # stay off the event loop)
        from .backup import build_backup_archive, schedule_backup_cleanup
        web_path, file_count = await self.hass.async_add_executor_job(
            build_backup_archive, self.hass
        )

        if web_path:
            schedule_backup_cleanup(self.hass, web_path)
        else:
            return self._show_backup_config_form(error="backup_build_failed")

        # Build an absolute URL. We prefer the same origin the user is already
        # on so pasting the URL into a new tab immediately reaches HA without
        # extra auth.
        download_url = web_path
        from homeassistant.helpers.network import get_url
        for candidate in (
            lambda: get_url(self.hass, prefer_external=False),
            lambda: self.hass.config.internal_url,
            lambda: self.hass.config.external_url,
        ):
            try:
                base = candidate()
            except Exception:
                base = None
            if base:
                download_url = base.rstrip("/") + web_path
                break

        return self._show_backup_config_form(
            download_url=download_url, file_count=file_count
        )

    def _show_backup_config_form(
        self,
        download_url: str = "",
        file_count: int = 0,
        error: str = "",
    ) -> FlowResult:
        errors = {"base": error} if error else None
        schema = {}
        if download_url:
            schema[vol.Optional(
                "download_url",
                default=download_url,
                description={"suggested_value": download_url},
            )] = str
        return self.async_show_form(
            step_id="backup_config",
            data_schema=vol.Schema(schema),
            description_placeholders={
                "file_count": str(file_count),
                "download_url": download_url,
            },
            errors=errors,
        )

    async def async_step_fetch_diagnostics(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Bundle recent integration logs + all-device attribute lists into a zip.

        The zip is written under config/www so it is served as a static file
        via the /local/ path. The fully-qualified absolute download URL is
        displayed directly in the form so the user can copy it and paste it
        into any browser tab to start the download.
        """
        if user_input is not None:
            return self.async_create_entry(title="", data={})

        from .diagnostics import build_diagnostics_archive, schedule_diagnostics_cleanup
        web_path, stats = await self.hass.async_add_executor_job(
            build_diagnostics_archive, self.hass, self._config_entry
        )

        if web_path:
            schedule_diagnostics_cleanup(self.hass, web_path)
        else:
            return self._show_fetch_diagnostics_form(error="diagnostics_build_failed")

        # Build an absolute URL (same origin as the user is on) so pasting the
        # URL into a new tab immediately reaches HA without extra auth.
        download_url = web_path
        from homeassistant.helpers.network import get_url
        for candidate in (
            lambda: get_url(self.hass, prefer_external=False),
            lambda: self.hass.config.internal_url,
            lambda: self.hass.config.external_url,
        ):
            try:
                base = candidate()
            except Exception:
                base = None
            if base:
                download_url = base.rstrip("/") + web_path
                break

        return self._show_fetch_diagnostics_form(
            download_url=download_url,
            record_count=stats.get("record_count", 0),
            device_count=stats.get("device_count", 0),
        )

    def _show_fetch_diagnostics_form(
        self,
        download_url: str = "",
        record_count: int = 0,
        device_count: int = 0,
        error: str = "",
    ) -> FlowResult:
        errors = {"base": error} if error else None
        schema = {}
        if download_url:
            schema[vol.Optional(
                "download_url",
                default=download_url,
                description={"suggested_value": download_url},
            )] = str
        return self.async_show_form(
            step_id="fetch_diagnostics",
            data_schema=vol.Schema(schema),
            description_placeholders={
                "record_count": str(record_count),
                "device_count": str(device_count),
                "download_url": download_url,
            },
            errors=errors,
        )

    async def async_step_clear_cache(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        if user_input is not None:
            storage_path = Path(self.hass.config.config_dir) / ".storage" / DOMAIN
            backup_path = Path(self.hass.config.config_dir) / ".storage" / f"{DOMAIN}-backup"

            if not storage_path.exists():
                return self.async_show_form(
                    step_id="clear_cache",
                    errors={"base": "no_cache_found"},
                )

            def _clear_cache():
                if backup_path.exists():
                    import shutil
                    shutil.rmtree(backup_path)
                storage_path.rename(backup_path)

            await self.hass.async_add_executor_job(_clear_cache)
            return self.async_create_entry(title="", data={})

        return self.async_show_form(
            step_id="clear_cache",
        )

    async def _refresh_cloud_device_info(self, devices: list) -> tuple[list, str]:
        """Refresh device info from cloud."""
        from .midea_lib.cloud import get_midea_cloud

        cloud_device_info = {}
        home_name = ""
        session = ClientSession()
        try:
            cloud = get_midea_cloud(
                cloud_name="Meiju Cloud",
                session=session,
                account=self._account,
                password=self._password,
            )
            if await cloud.login():
                device_ids = [d.get(CONF_DEVICE_ID) for d in devices if d.get(CONF_DEVICE_ID)]
                cloud_devices = await cloud.list_appliances(home_id=None) or {}
                for device_id in device_ids:
                    if device_id in cloud_devices:
                        device = cloud_devices[device_id]
                        if not home_name:
                            home_name = device.get("home_name", "")
                        cloud_device_info[device_id] = {
                            CONF_SN: device.get("sn", ""),
                            CONF_SN8: device.get("sn8", ""),
                            CONF_PRODUCT_MODEL: device.get("model", ""),
                            CONF_MODEL_NUMBER: device.get("model_number", ""),
                            CONF_DEVICE_NAME: device.get("name", ""),
                            CONF_CATEGORY: device.get("category", ""),
                            CONF_BRAND: device.get("brand", ""),
                            CONF_HOME_NAME: device.get("home_name", ""),
                            CONF_ROOM_NAME: device.get("room_name", ""),
                        }
                _LOGGER.info("device info refreshed from cloud: count=%d", len(cloud_device_info))
        except (socket.error, OSError, ValueError, json.JSONDecodeError, MideaError) as err:
            _LOGGER.warning("device info refresh failed: error=%s", err)
        finally:
            await session.close()

        for device in devices:
            device_id = device.get(CONF_DEVICE_ID)
            if device_id in cloud_device_info:
                device.update(cloud_device_info[device_id])

        return devices, home_name

    async def async_step_configure_polling(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Configure polling interval for devices with polling_attributes."""
        from homeassistant.helpers import translation as ha_translation

        devices = self._devices_data

        # Get translations for current language
        current_language = self.hass.config.language or "en"
        translations = await ha_translation.async_get_translations(
            self.hass, current_language, "options", {DOMAIN}
        )

        def _translate(key: str, default: str) -> str:
            """Get translated string from translations dict."""
            full_key = f"options.step.configure_polling.data.{key}"
            for k in [full_key, f"component.{DOMAIN}.{full_key}"]:
                if k in translations:
                    return translations[k]
            return default

        # Find devices that have polling_attributes configured in their device_mapping
        from .device_mapping import get_device_mapping, is_d9_polling_device, is_d9_push_driven
        configurable_devices = []

        # Define polling options: disabled and intervals in seconds
        polling_options = {
            "disabled": _translate("option_disabled", "off"),
            "1": _translate("option_1s", "1s"),
            "2": _translate("option_2s", "2s"),
            "3": _translate("option_3s", "3s"),
            "4": _translate("option_4s", "4s"),
            "5": _translate("option_5s", "5s"),
            "10": _translate("option_10s", "10s"),
            "15": _translate("option_15s", "15s"),
            "20": _translate("option_20s", "20s"),
            "25": _translate("option_25s", "25s"),
            "30": _translate("option_30s", "30s"),
        }

        # D9 poll thread options: running interval 1-5s (standby +1s)
        d9_polling_options = {
            "1": _translate("option_1s", "1s"),
            "2": _translate("option_2s", "2s"),
            "3": _translate("option_3s", "3s"),
            "4": _translate("option_4s", "4s"),
            "5": _translate("option_5s", "5s")
        }

        # Cloud devices (cloud_v2/cloud_v1) refresh state via periodic
        # cloud queries; offer longer intervals to avoid API pressure.
        cloud_polling_options = {
            "3": "3s",
            "5": "5s",
            "10": "10s",
            "15": "15s",
            "20": "20s",
            "25": "25s",
            "30": "30s",
        }

        for device in devices:
            device_id = device.get(CONF_DEVICE_ID)
            device_type_str = device.get(CONF_DEVICE_TYPE, "0")
            model = device.get(CONF_PRODUCT_MODEL, "")
            sn8 = device.get(CONF_SN8, "")
            category = device.get(CONF_CATEGORY, "")

            # Cloud devices are always periodically refreshed via the cloud
            # API; configure their scan interval instead of LAN polling.
            connection_type = device.get(CONF_CONNECTION_TYPE, CONNECTION_TYPE_LAN)
            if connection_type in (CONNECTION_TYPE_CLOUD_V2, CONNECTION_TYPE_CLOUD_V1):
                device_name = device.get(CONF_DEVICE_NAME, f"Device {device_id}")
                current_interval = str(device.get("scan_interval", DEFAULT_CLOUD_SCAN_INTERVAL))
                if current_interval not in cloud_polling_options:
                    current_interval = "30"
                configurable_devices.append({
                    "device_id": device_id,
                    "device_name": device_name,
                    "current_selection": current_interval,
                    "options": cloud_polling_options,
                    "is_cloud": True,
                })
                continue

            try:
                if isinstance(device_type_str, int):
                    device_type_int = device_type_str
                elif isinstance(device_type_str, str):
                    device_type_int = int(device_type_str, 16)
                else:
                    device_type_int = 0
            except ValueError:
                device_type_int = 0

            device_mapping = get_device_mapping(device_type_int, model, sn8, category)
            polling_query = device_mapping.get("polling_query")
            d9_polling = is_d9_polling_device(device_type_int, device_mapping)
            # Three-drum models are push-driven: no polling interval to configure
            push_driven = is_d9_push_driven(device_mapping)
            # Check if device supports polling (based on existence of polling_query,
            # or the dedicated poll thread for D9 polling devices)
            enable_polling = (
                polling_query is not None and isinstance(polling_query, list) and len(polling_query) > 0
            ) or (d9_polling and not push_driven)

            if enable_polling:
                device_name = device.get(CONF_DEVICE_NAME, f"Device {device_id}")
                current_interval = device.get("polling_interval", 1 if d9_polling else 30)
                polling_enabled = device.get("polling_enabled", True)
                device_options = d9_polling_options if d9_polling else polling_options

                # Determine current selection based on enabled status and interval
                if not polling_enabled:
                    current_selection = "disabled"
                else:
                    current_selection = str(current_interval)
                    if current_selection not in device_options:
                        current_selection = "1" if d9_polling else "30"

                configurable_devices.append({
                    "device_id": device_id,
                    "device_name": device_name,
                    "current_selection": current_selection,
                    "options": device_options,
                    "is_cloud": False,
                })

        if not configurable_devices:
            return self.async_abort(reason="no_configurable_devices")

        # Build form schema with Select dropdown for each device
        schema_dict = {}
        device_name_count = {}
        device_info_lines = []

        polling_status_label = _translate("polling_status_label", "Polling: {status}")

        for i, device_info in enumerate(configurable_devices, 1):
            device_id = device_info["device_id"]
            device_name = device_info["device_name"]
            current_selection = device_info["current_selection"]
            device_options = device_info["options"]

            if device_name in device_name_count:
                device_name_count[device_name] += 1
                base_key = f"{device_name}_{device_name_count[device_name]}"
            else:
                device_name_count[device_name] = 1
                base_key = device_name

            # Create a single Select dropdown instead of boolean + slider
            # Use SelectSelector to force dropdown rendering (vol.In renders as
            # radio buttons when there are <= 5 options, e.g. D9 polling devices)
            select_options = [
                {"value": val, "label": label}
                for val, label in device_options.items()
            ]
            schema_dict[vol.Optional(base_key, default=current_selection)] = SelectSelector(
                SelectSelectorConfig(
                    options=select_options,
                    mode=SelectSelectorMode.DROPDOWN,
                )
            )

            if not hasattr(self, '_polling_device_mapping'):
                self._polling_device_mapping = {}
            self._polling_device_mapping[base_key] = {
                'device_id': device_id,
                'device_name': device_name,
                'is_cloud': device_info.get("is_cloud", False),
            }

            # Get display text for current selection
            selection_text = device_options.get(current_selection, current_selection)
            device_info_lines.append(f"{i}. {device_name} ({device_id}) - {selection_text}")

        device_info_text = "\n".join(device_info_lines)
        placeholders = {
            "device_count": str(len(configurable_devices)),
            "device_info": device_info_text
        }

        if user_input is not None:
            # Update polling settings for selected devices
            import copy
            new_data = copy.deepcopy(dict(self._config_entry.data))
            updated = False

            devices_list = new_data.get("devices", [])

            # Use the mapping to find which device corresponds to each field
            for base_key, device_info in getattr(self, '_polling_device_mapping', {}).items():
                device_id = device_info['device_id']

                # Find the device in devices list
                for device in devices_list:
                    if device.get(CONF_DEVICE_ID) == device_id:
                        # Get selected value from dropdown
                        if base_key in user_input:
                            selected_value = user_input[base_key]
                            is_cloud = device_info.get('is_cloud', False)

                            if is_cloud:
                                # Cloud devices: save the scan interval
                                try:
                                    interval = float(selected_value)
                                    if interval.is_integer():
                                        interval = int(interval)
                                    device["scan_interval"] = interval
                                    _LOGGER.debug(
                                        "cloud scan interval set: device=%s device_id=%s interval=%ss",
                                        device_info['device_name'],
                                        device_id,
                                        interval
                                    )
                                except (ValueError, TypeError):
                                    _LOGGER.warning(
                                        "invalid cloud interval value: value=%s device=%s device_id=%s",
                                        selected_value,
                                        device_info['device_name'],
                                        device_id
                                    )
                            elif selected_value == "disabled":
                                # Polling disabled
                                device["polling_enabled"] = False
                                _LOGGER.debug(
                                    "polling disabled: device=%s device_id=%s",
                                    device_info['device_name'],
                                    device_id
                                )
                            else:
                                # Polling enabled with specific interval
                                try:
                                    interval = float(selected_value)
                                    if interval.is_integer():
                                        interval = int(interval)
                                    device["polling_enabled"] = True
                                    device["polling_interval"] = interval
                                    _LOGGER.debug(
                                        "polling interval set: device=%s device_id=%s interval=%ss",
                                        device_info['device_name'],
                                        device_id,
                                        interval
                                    )
                                except (ValueError, TypeError):
                                    _LOGGER.warning(
                                        "invalid polling value: value=%s device=%s device_id=%s",
                                        selected_value,
                                        device_info['device_name'],
                                        device_id
                                    )

                            updated = True
                        break

            # Always update the entry to ensure changes are saved
            self.hass.config_entries.async_update_entry(
                self._config_entry,
                data=new_data,
            )

            _LOGGER.info("polling config saved: updated=%s", updated)

            if updated:
                # Reload to apply changes
                await self.hass.config_entries.async_reload(self._config_entry.entry_id)

            return self.async_create_entry(title="", data={})

        return self.async_show_form(
            step_id="configure_polling",
            data_schema=vol.Schema(schema_dict),
            description_placeholders=placeholders,
            last_step=False,
        )

    async def async_step_configure_notifications(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Configure device online/offline notifications."""
        current_data = dict(self._config_entry.data)
        current_offline = current_data.get("notify_offline", True)
        current_online = current_data.get("notify_online", True)

        if user_input is not None:
            new_data = {
                **current_data,
                "notify_offline": user_input.get("notify_offline", True),
                "notify_online": user_input.get("notify_online", True),
            }
            self.hass.config_entries.async_update_entry(
                self._config_entry,
                data=new_data,
            )
            return self.async_create_entry(title="", data={})

        return self.async_show_form(
            step_id="configure_notifications",
            data_schema=vol.Schema({
                vol.Optional("notify_offline", default=current_offline): bool,
                vol.Optional("notify_online", default=current_online): bool,
            }),
            description_placeholders={
                "current_offline_status": "enabled" if current_offline else "disabled",
                "current_online_status": "enabled" if current_online else "disabled",
            },
            last_step=True,
        )

    async def async_step_configure_update_check(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Configure automatic update check interval."""
        from homeassistant.helpers import translation as ha_translation
        from .const import (
            CONF_UPDATE_CHECK_INTERVAL,
            UPDATE_CHECK_DEFAULT,
            UPDATE_CHECK_OFF,
            UPDATE_CHECK_12H,
            UPDATE_CHECK_24H,
        )

        current_language = self.hass.config.language or "en"
        translations = await ha_translation.async_get_translations(
            self.hass, current_language, "options", {DOMAIN}
        )

        def _translate(key: str, default: str) -> str:
            full_key = f"options.step.configure_update_check.data.{key}"
            for k in [full_key, f"component.{DOMAIN}.{full_key}"]:
                if k in translations:
                    return translations[k]
            return default

        interval_options = {
            UPDATE_CHECK_OFF: _translate("option_off", "off"),
            UPDATE_CHECK_12H: _translate("option_12h", "12h"),
            UPDATE_CHECK_24H: _translate("option_24h", "24h"),
        }

        current_data = dict(self._config_entry.data)
        current_interval = current_data.get(CONF_UPDATE_CHECK_INTERVAL, UPDATE_CHECK_DEFAULT)

        if user_input is not None:
            new_data = {
                **current_data,
                CONF_UPDATE_CHECK_INTERVAL: user_input.get(CONF_UPDATE_CHECK_INTERVAL, UPDATE_CHECK_DEFAULT),
            }
            self.hass.config_entries.async_update_entry(
                self._config_entry,
                data=new_data,
            )
            # Update the periodic check schedule without reloading the whole
            # integration (reloading disconnects and reconnects all devices).
            update_entity = self.hass.data.get(DOMAIN, {}).get(
                self._config_entry.entry_id, {}
            ).get("update_entity")
            if update_entity:
                await update_entity.async_reschedule_check()
            return self.async_create_entry(title="", data={})

        return self.async_show_form(
            step_id="configure_update_check",
            data_schema=vol.Schema({
                vol.Required(
                    CONF_UPDATE_CHECK_INTERVAL,
                    default=current_interval,
                ): vol.In(interval_options),
            }),
            description_placeholders={
                "current_interval": interval_options.get(current_interval, current_interval),
            },
            last_step=True,
        )

    async def async_step_configure_cloud_stats(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Configure the cloud statistics polling interval."""
        from datetime import timedelta

        from homeassistant.helpers import translation as ha_translation
        from .const import (
            CLOUD_STATS_INTERVAL_1H,
            CLOUD_STATS_INTERVAL_3H,
            CLOUD_STATS_INTERVAL_6H,
            CLOUD_STATS_INTERVAL_12H,
            CLOUD_STATS_INTERVAL_24H,
            CLOUD_STATS_INTERVAL_DISABLED,
            CLOUD_STATS_INTERVAL_DEFAULT,
            CONF_CLOUD_STATS_INTERVAL,
            DEFAULT_CLOUD_STATS_SCAN_INTERVAL,
        )

        current_language = self.hass.config.language or "en"
        translations = await ha_translation.async_get_translations(
            self.hass, current_language, "options", {DOMAIN}
        )

        def _translate(key: str, default: str) -> str:
            full_key = f"options.step.configure_cloud_stats.data.{key}"
            for k in [full_key, f"component.{DOMAIN}.{full_key}"]:
                if k in translations:
                    return translations[k]
            return default

        interval_options = {
            CLOUD_STATS_INTERVAL_DISABLED: _translate("option_disabled", "Disabled"),
            CLOUD_STATS_INTERVAL_1H: _translate("option_1h", "1h"),
            CLOUD_STATS_INTERVAL_3H: _translate("option_3h", "3h"),
            CLOUD_STATS_INTERVAL_6H: _translate("option_6h", "6h"),
            CLOUD_STATS_INTERVAL_12H: _translate("option_12h", "12h"),
            CLOUD_STATS_INTERVAL_24H: _translate("option_24h", "24h"),
        }

        current_data = dict(self._config_entry.data)
        current_interval = current_data.get(
            CONF_CLOUD_STATS_INTERVAL, CLOUD_STATS_INTERVAL_DEFAULT
        )

        if user_input is not None:
            new_interval = user_input.get(
                CONF_CLOUD_STATS_INTERVAL, CLOUD_STATS_INTERVAL_DEFAULT
            )
            self.hass.config_entries.async_update_entry(
                self._config_entry,
                data={**current_data, CONF_CLOUD_STATS_INTERVAL: new_interval},
            )
            was_disabled = current_interval == CLOUD_STATS_INTERVAL_DISABLED
            is_disabled = new_interval == CLOUD_STATS_INTERVAL_DISABLED
            if was_disabled != is_disabled:
                # Toggling on/off changes whether the stats coordinator and its
                # sensors exist at all, so the entry must be reloaded.
                await self.hass.config_entries.async_reload(self._config_entry.entry_id)
                return self.async_create_entry(title="", data={})
            if is_disabled:
                return self.async_create_entry(title="", data={})
            try:
                seconds = int(new_interval) * 60 * 60
            except (TypeError, ValueError):
                seconds = DEFAULT_CLOUD_STATS_SCAN_INTERVAL
            # Reschedule the running coordinators instead of reloading the entry,
            # which would disconnect and reconnect every device.
            entry_data = self.hass.data.get(DOMAIN, {}).get(
                self._config_entry.entry_id, {}
            )
            for item in entry_data.values():
                if not isinstance(item, dict):
                    continue
                coordinator = item.get("cloud_stats_coordinator")
                if coordinator is None:
                    continue
                coordinator.update_interval = timedelta(seconds=seconds)
                await coordinator.async_request_refresh()
            return self.async_create_entry(title="", data={})

        return self.async_show_form(
            step_id="configure_cloud_stats",
            data_schema=vol.Schema({
                vol.Required(
                    CONF_CLOUD_STATS_INTERVAL,
                    default=current_interval,
                ): vol.In(interval_options),
            }),
            description_placeholders={
                "current_interval": interval_options.get(
                    current_interval, current_interval
                ),
            },
            last_step=True,
        )
