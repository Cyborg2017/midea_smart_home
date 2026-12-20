import asyncio
import logging
import os
from pathlib import Path

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.typing import ConfigType
from homeassistant.helpers import device_registry
from homeassistant.helpers.aiohttp_client import async_get_clientsession
import voluptuous as vol

from .const import (
    CONF_ACCOUNT,
    CONF_BRAND,
    CONF_CATEGORY,
    CONF_CONNECTION_TYPE,
    CONF_DISCOVERY,
    CONF_DEVICE_ID,
    CONF_DEVICE_NAME,
    CONF_DEVICE_TYPE,
    CONF_IP,
    CONF_KEY,
    CONF_LUA_FILE,
    CONF_MANUFACTURER_CODE,
    CONF_PASSWORD,
    CONF_PRODUCT_MODEL,
    CONF_MODEL_NUMBER,
    CONF_PORT,
    CONF_PROTOCOL,
    CONF_CLOUD_STATS_INTERVAL,
    CONF_ROOM_NAME,
    CONF_SN,
    CONF_SN8,
    CONF_TOKEN,
    CONF_UNICAST_SCAN_TIMEOUT,
    CONF_UNICAST_SEND_INTERVAL,
    CLOUD_STATS_INTERVAL_DEFAULT,
    CONNECTION_TYPE_CLOUD_V1,
    CONNECTION_TYPE_CLOUD_V2,
    CONNECTION_TYPE_LAN,
    DEFAULT_CLOUD_SCAN_INTERVAL,
    DEFAULT_CLOUD_STATS_SCAN_INTERVAL,
    DEFAULT_PORT,
    DEFAULT_UNICAST_SCAN_TIMEOUT,
    DEFAULT_UNICAST_SEND_INTERVAL,
    DEVICE_TYPES,
    DISCOVERY_OPTIONS_KEY,
    DOMAIN,
    PLATFORMS,
    LUA_COMMON_PATH,
    LUA_CUSTOM_PATH,
    ProtocolVersion,
)
from .config_flow import get_lua_custom_path, get_lua_file_path
from .coordinator import MideaCloudStatsCoordinator, MideaCoordinator
from .entity import BRAND_NAMES_KEY, async_load_brand_names
from .midea_lib.cloud import MeijuCloud
from .midea_lib.app_stats import is_cloud_stats_supported
from .midea_lib.cloud_runtime import CloudV1Device, CloudV2Device
from .midea_lib.device import MideaDevice
from .midea_lib.lua import write_file, ensure_lua_files
from .device_mapping import get_device_mapping, is_d9_polling_device, is_d9_push_driven
from .device_mapping.cloud_v2 import get_cloud_v2_mapping

from .midea_lib.logger import device_logger, prefix_logger

_LOGGER = logging.getLogger(__name__)
_LOGGER = prefix_logger(_LOGGER, "[init]")

# Optional YAML discovery tuning. Defaults preserve the original unicast
# burst behavior; a non-zero interval spaces probes out and drains replies.
_DISCOVERY_YAML_SCHEMA = vol.Schema(
    {
        vol.Optional(CONF_UNICAST_SEND_INTERVAL): vol.All(
            vol.Coerce(float), vol.Range(min=0.0, max=5.0)
        ),
        vol.Optional(CONF_UNICAST_SCAN_TIMEOUT): vol.All(
            vol.Coerce(float), vol.Range(min=1.0, max=60.0)
        ),
    },
    extra=vol.PREVENT_EXTRA,
)

_DOMAIN_YAML_SCHEMA = vol.Schema(
    {
        vol.Optional(CONF_DISCOVERY): _DISCOVERY_YAML_SCHEMA,
    },
    extra=vol.PREVENT_EXTRA,
)

CONFIG_SCHEMA = vol.Schema(
    {
        vol.Optional(DOMAIN): vol.Any(None, _DOMAIN_YAML_SCHEMA),
    },
    extra=vol.ALLOW_EXTRA,
)

async def async_setup(hass: HomeAssistant, config: ConfigType) -> bool:
    hass.data.setdefault(DOMAIN, {})

    discovery_config = (config.get(DOMAIN) or {}).get(CONF_DISCOVERY) or {}
    hass.data[DOMAIN][DISCOVERY_OPTIONS_KEY] = {
        CONF_UNICAST_SEND_INTERVAL: discovery_config.get(
            CONF_UNICAST_SEND_INTERVAL, DEFAULT_UNICAST_SEND_INTERVAL
        ),
        CONF_UNICAST_SCAN_TIMEOUT: discovery_config.get(
            CONF_UNICAST_SCAN_TIMEOUT, DEFAULT_UNICAST_SCAN_TIMEOUT
        ),
    }

    lua_path = hass.config.path(LUA_COMMON_PATH)
    os.makedirs(lua_path, exist_ok=True)

    cjson, bit, cjson_lua, bit_lua = await hass.async_add_executor_job(
        ensure_lua_files, lua_path
    )

    if not os.path.exists(cjson):
        success = await hass.async_add_executor_job(write_file, cjson, cjson_lua)
        if success:
            _LOGGER.info("created cjson.lua: path=%s", cjson)

    if not os.path.exists(bit):
        success = await hass.async_add_executor_job(write_file, bit, bit_lua)
        if success:
            _LOGGER.info("created bit.lua: path=%s", bit)

    return True

def _cloud_stats_interval(entry: ConfigEntry) -> int:
    """Return the configured cloud statistics polling interval in seconds."""
    value = entry.data.get(CONF_CLOUD_STATS_INTERVAL, CLOUD_STATS_INTERVAL_DEFAULT)
    try:
        return int(value) * 60 * 60
    except (TypeError, ValueError):
        return DEFAULT_CLOUD_STATS_SCAN_INTERVAL

async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    hass.data.setdefault(DOMAIN, {})
    hass.data[DOMAIN].setdefault(entry.entry_id, {})
    hass.data[DOMAIN][BRAND_NAMES_KEY] = await async_load_brand_names(hass)

    # Attach (once) the in-memory log ring buffer so recent integration logs
    # can be dumped on demand from the options flow (fetch diagnostics).
    from .diagnostics import install_ring_buffer
    install_ring_buffer()

    devices = entry.data.get("devices", [])
    if not devices:
        devices = [entry.data]

    language = hass.config.language or "en"

    # Cloud clients are cached globally (per account) rather than per config
    # entry. The cloud allows one active token per account/device, so a second
    # login invalidates the first one; per-entry clients would keep kicking
    # each other out and trigger repeated "new device signed in" app alerts.
    shared_cloud = hass.data[DOMAIN].setdefault("cloud_shared", {})
    cloud_clients: dict[str, object | None] = shared_cloud.setdefault("clients", {})
    cloud_client_tasks: dict[str, asyncio.Task] = shared_cloud.setdefault("tasks", {})

    def _client_key(cloud_kind: str) -> str:
        """Key the shared cloud client by cloud kind and account."""
        return f"{cloud_kind}:{entry.data.get(CONF_ACCOUNT) or ''}"

    async def _create_cloud_client(cloud_kind: str):
        account = entry.data.get(CONF_ACCOUNT) or ""
        password = entry.data.get(CONF_PASSWORD) or ""
        client_key = _client_key(cloud_kind)
        if not account or not password:
            _LOGGER.error(
                "cloud credentials missing, cloud devices cannot be initialised: cloud=%s",
                cloud_kind,
            )
            cloud_clients[client_key] = None
            return None
        session = async_get_clientsession(hass)
        # Persist session so a restart reuses the valid token (no password login push).
        session_file = hass.config.path(
            ".storage", DOMAIN, f"session_{account}.json"
        )
        client = MeijuCloud(
            "Meiju Cloud", session, account, password, session_file=session_file
        )
        try:
            if await client.login():
                _LOGGER.info("cloud login ok: cloud=%s", cloud_kind)
            else:
                _LOGGER.warning("cloud login failed: cloud=%s", cloud_kind)
        except Exception as e:
            _LOGGER.warning(
                "cloud login error: cloud=%s error=%s", cloud_kind, e
            )
        cloud_clients[_client_key(cloud_kind)] = client
        return client

    async def get_cloud_client(cloud_kind: str):
        """Return the cached cloud client, logging in once per cloud kind."""
        client_key = _client_key(cloud_kind)
        if client_key in cloud_clients:
            return cloud_clients[client_key]
        task = cloud_client_tasks.get(client_key)
        if task is None:
            task = asyncio.create_task(_create_cloud_client(cloud_kind))
            cloud_client_tasks[client_key] = task
        return await task

    async def init_single_device(device_data: dict) -> dict | None:
        device_id = device_data[CONF_DEVICE_ID]
        connection_type = device_data.get(CONF_CONNECTION_TYPE, CONNECTION_TYPE_LAN)
        ip_address = device_data.get(CONF_IP, "")
        port = device_data.get(CONF_PORT, DEFAULT_PORT)
        token = device_data.get(CONF_TOKEN, "")
        key = device_data.get(CONF_KEY, "")
        lua_file = device_data.get(CONF_LUA_FILE, "")
        sn = device_data.get(CONF_SN, "")
        sn8 = device_data.get(CONF_SN8, "")
        model = device_data.get(CONF_PRODUCT_MODEL, "")
        device_type = device_data.get(CONF_DEVICE_TYPE)
        if isinstance(device_type, int):
            device_type_int = device_type
        elif isinstance(device_type, str):
            try:
                device_type_int = int(device_type, 16)
            except ValueError:
                device_type_int = 0
        else:
            device_type_int = 0

        lua_file = ""
        if connection_type == CONNECTION_TYPE_LAN:
            # Priority: use custom Lua file from integration's lua folder if it exists,
            # otherwise fall back to the cloud-downloaded file (new name, then old name for compatibility)
            component_dir = str(Path(__file__).parent)
            custom_lua_path = get_lua_custom_path(component_dir, device_type_int, sn8)
            storage_lua_path_new = get_lua_file_path(hass.config.config_dir, device_id, device_type_int, sn8)
            # Legacy naming with device_id prefix (for backward compatibility)
            legacy_storage_dir = Path(hass.config.config_dir) / ".storage" / DOMAIN / "lua_devices"
            if sn8:
                legacy_storage_path = legacy_storage_dir / f"{device_id}_T0x{hex(device_type_int)[2:].upper()}_{sn8}.lua"
            else:
                legacy_storage_path = legacy_storage_dir / f"{device_id}_T0x{hex(device_type_int)[2:].upper()}.lua"

            for path, source in [
                (custom_lua_path, "custom"),
                (storage_lua_path_new, "storage (new)"),
                (legacy_storage_path, "storage (legacy)"),
            ]:
                if path.exists():
                    lua_file = str(path)
                    _LOGGER.info("using lua file: source=%s path=%s", source, lua_file)
                    break

            if not lua_file:
                entry_lua = device_data.get(CONF_LUA_FILE, "")
                if entry_lua and Path(entry_lua).exists():
                    lua_file = entry_lua
                    _LOGGER.info("using lua file: source=entry_data path=%s", lua_file)

            if not lua_file:
                _LOGGER.warning(
                    "no lua file found: device_id=%s type=0x%s sn8=%s "
                    "checked=%s, %s, %s",
                    device_id, hex(device_type_int)[2:].upper(), sn8,
                    custom_lua_path, storage_lua_path_new, legacy_storage_path
                )

        device_name = device_data.get(CONF_DEVICE_NAME, "")
        if not device_name:
            device_name = DEVICE_TYPES.get(device_type_int, f"Device {device_type}")

        room_name = device_data.get(CONF_ROOM_NAME, "")
        area = room_name

        category = device_data.get(CONF_CATEGORY, "")
        protocol = device_data.get(CONF_PROTOCOL, ProtocolVersion.V3)

        lua_common_dir = str(Path(hass.config.config_dir) / LUA_COMMON_PATH)

        if connection_type == CONNECTION_TYPE_CLOUD_V2:
            device_mapping = get_cloud_v2_mapping(device_type_int, model, sn8, category)
        else:
            device_mapping = get_device_mapping(device_type_int, model, sn8, category)
        calculate_config = device_mapping.get("calculate", {})
        centralized = list(device_mapping.get("centralized", []))
        default_values = dict(device_mapping.get("default_values", {}))
        initial_query = device_mapping.get("initial_query")
        polling_query = device_mapping.get("polling_query")
        control_type = device_mapping.get("control_type")
        initial_control = device_mapping.get("initial_control")
        # D9 drum location ids (default: left=1/right=2; some models use 3/4)
        drum_locations = device_mapping.get("drum_locations")
        # Check if polling is supported (based on existence of polling_query,
        # or the dedicated poll thread for D9 polling devices)
        d9_polling = is_d9_polling_device(device_type_int, device_mapping)
        # Three-drum models are push-driven: no polling interval to configure
        push_driven = is_d9_push_driven(device_mapping)
        enable_polling = (
            polling_query is not None and isinstance(polling_query, list) and len(polling_query) > 0
        ) or (d9_polling and not push_driven)
        # Get polling settings from device data (user configurable via Options)
        polling_enabled = device_data.get("polling_enabled", True)  # Default to enabled
        # D9 polling devices: per-drum refresh interval defaults to 1s
        # (standby +1s), others default to 30s
        polling_interval = device_data.get("polling_interval", 1 if d9_polling else 30)
        # Only enable polling if both device_mapping supports it AND user has enabled it
        effective_polling = enable_polling and polling_enabled
        _LOGGER.debug(
            "polling config: device_id=%s supported=%s interval=%s query=%s",
            device_id,
            enable_polling,
            polling_interval,
            polling_query
        )

        entities_cfg = (device_mapping.get("entities") or {})
        for platform_cfg in entities_cfg.values():
            if not isinstance(platform_cfg, dict):
                continue
            for entity_key, ecfg in platform_cfg.items():
                if not isinstance(ecfg, dict):
                    continue
                if "default_value" in ecfg:
                    attr_name = ecfg.get("attribute", entity_key)
                    default_values[attr_name] = ecfg["default_value"]

        # Cloud devices need a logged-in cloud client. LAN devices only need
        # one when they expose cloud statistics and the account is available.
        # Both cloud_v2 and cloud_v1 use the Meiju account.
        stats_supported = is_cloud_stats_supported(
            device_type_int,
            device_data.get(CONF_MODEL_NUMBER, 0),
        )
        cloud_kind = {
            CONNECTION_TYPE_CLOUD_V2: "meiju",
            CONNECTION_TYPE_CLOUD_V1: "meiju",
        }.get(connection_type)
        if (
            cloud_kind is None
            and stats_supported
            and entry.data.get(CONF_ACCOUNT)
            and entry.data.get(CONF_PASSWORD)
        ):
            cloud_kind = "meiju"
        cloud_client = None
        if cloud_kind:
            cloud_client = await get_cloud_client(cloud_kind)
            if cloud_client is None and connection_type != CONNECTION_TYPE_LAN:
                _LOGGER.error(
                    "cloud device not initialised (no cloud client): "
                    "device_id=%s name=%s connection_type=%s",
                    device_id, device_name, connection_type,
                )
                return None
        elif stats_supported:
            _LOGGER.debug(
                "cloud stats skipped (no account in entry): device_id=%s", device_id
            )

        def init_device():
            if connection_type == CONNECTION_TYPE_CLOUD_V2:
                device = CloudV2Device(
                    hass,
                    cloud_client,
                    appliance_code=device_id,
                    device_id=device_id,
                    device_type=device_type_int,
                    device_name=device_name,
                    device_mapping=device_mapping,
                    scan_interval=device_data.get("scan_interval", DEFAULT_CLOUD_SCAN_INTERVAL),
                )
                device.open()
                return device
            if connection_type == CONNECTION_TYPE_CLOUD_V1:
                device = CloudV1Device(
                    hass,
                    cloud_client,
                    appliance_code=device_id,
                    device_id=device_id,
                    device_type=device_type_int,
                    device_name=device_name,
                    device_mapping=device_mapping,
                    scan_interval=device_data.get("scan_interval", DEFAULT_CLOUD_SCAN_INTERVAL),
                    sn=sn,
                    sn8=sn8,
                    model_number=device_data.get(CONF_MODEL_NUMBER, 0),
                    manufacturer_code=device_data.get(CONF_MANUFACTURER_CODE, "0000"),
                    category=category,
                )
                device.open()
                return device
            device = MideaDevice(
                device_id=device_id,
                device_type=device_type_int,
                ip_address=ip_address,
                port=port,
                token=token,
                key=key,
                protocol=protocol,
                model=device_data.get(CONF_PRODUCT_MODEL, ""),
                subtype=0,
                sn=sn,
                sn8=sn8,
                lua_file=lua_file,
                lua_common_dir=lua_common_dir,
                device_name=device_name,
                calculate_config=calculate_config,
                centralized=centralized,
                default_values=default_values,
                category=category,
                enable_polling=effective_polling,
                polling_interval=polling_interval,
                initial_query=initial_query,
                polling_query=polling_query,
                drum_locations=drum_locations,
                control_type=control_type,
            )
            device.open()
            import time
            for _ in range(10):
                if device.available:
                    break
                time.sleep(0.5)
            return device

        try:
            device = await hass.async_add_executor_job(init_device)

            if connection_type == CONNECTION_TYPE_LAN and not device.available:
                _LOGGER.warning("device connect failed, will retry in background: device_id=%s", device_id)

            coordinator = MideaCoordinator(
                hass,
                device,
                device_name,
                area,
                config_entry=entry,
                connection_type=connection_type,
                device_mapping=device_mapping,
                brand=device_data.get(CONF_BRAND, ""),
            )

            cloud_stats_coordinator = None
            if stats_supported and cloud_client is not None and _cloud_stats_interval(entry) > 0:
                cloud_stats_coordinator = MideaCloudStatsCoordinator(
                    hass,
                    cloud_client,
                    device_id=device_id,
                    device_type=device_type_int,
                    sn8=sn8,
                    category=category,
                    project_no=str(device_data.get("project_no") or ""),
                    update_interval=_cloud_stats_interval(entry),
                    model_number=device_data.get(CONF_MODEL_NUMBER, 0),
                    drum_locations=device_mapping.get("drum_locations"),
                )

            if connection_type == CONNECTION_TYPE_LAN:
                if initial_query and isinstance(initial_query, list):
                    for item in initial_query:
                        if isinstance(item, dict):
                            if len(item) == 0:
                                device.refresh_status({})
                            elif len(item) == 1:
                                key = list(item.keys())[0]
                                device.refresh_status({"query_type": key})
                        elif isinstance(item, set) and len(item) == 1:
                            key = list(item)[0]
                            device.refresh_status({"query_type": key})
                        await asyncio.sleep(0.3)
                else:
                    device.refresh_status()

                if device.available:
                    for _ in range(10):
                        if coordinator.data is not None:
                            break
                        await asyncio.sleep(0.3)

                    # Fallback: if the init query returned no real data, send init
                    # controls (e.g. lock on→off) to trigger a full status push.
                    # Use truthiness so an availability-only {} doesn't mask the
                    # missing status (availability update leaves _data empty).
                    if not coordinator.data and initial_control and isinstance(initial_control, list):
                        for control in initial_control:
                            if isinstance(control, dict) and control:
                                device.set_attributes(control)
                                await asyncio.sleep(0.3)
                        for _ in range(10):
                            if coordinator.data:
                                break
                            await asyncio.sleep(0.3)

                    if not coordinator.data:
                        device_logger(_LOGGER, device_name, device_id).warning(
                            "no initial data, will retry in background: device_id=%s",
                            device_id,
                        )
            else:
                # Cloud polling runs in the device task; just wait briefly for
                # the first status so entities can be created with data.
                device.refresh_status()
                for _ in range(10):
                    if coordinator.data:
                        break
                    await asyncio.sleep(0.3)
                if not coordinator.data:
                    device_logger(_LOGGER, device_name, device_id).warning(
                        "no initial cloud data, will retry in background: device_id=%s",
                        device_id,
                    )

            return {
                "coordinator": coordinator,
                "device": device,
                CONF_DEVICE_ID: device_id,
                CONF_DEVICE_TYPE: device_type,
                CONF_SN8: sn8,
                CONF_SN: sn,
                CONF_PRODUCT_MODEL: device_data.get(CONF_PRODUCT_MODEL, ""),
                CONF_MODEL_NUMBER: device_data.get(CONF_MODEL_NUMBER, ""),
                CONF_DEVICE_NAME: device_name,
                CONF_PROTOCOL: protocol,
                CONF_CATEGORY: category,
                CONF_BRAND: device_data.get(CONF_BRAND, ""),
                CONF_CONNECTION_TYPE: connection_type,
                "cloud_stats_coordinator": cloud_stats_coordinator,
            }
        except Exception as e:
            _LOGGER.error("device initialization failed: device_id=%s error=%s", device_id, e)
            return None

    tasks = [init_single_device(device_data) for device_data in devices]
    results = await asyncio.gather(*tasks, return_exceptions=True)

    for i, result in enumerate(results):
        if isinstance(result, Exception):
            _LOGGER.error("device initialization task failed: index=%d error=%s", i, result)
        elif result is not None:
            device_id = result[CONF_DEVICE_ID]
            hass.data[DOMAIN][entry.entry_id][str(device_id)] = result
            stats_coordinator = result.get("cloud_stats_coordinator")
            if stats_coordinator is not None:
                hass.async_create_task(stats_coordinator.async_refresh())

    try:
        await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    except (ValueError, KeyError, OSError) as e:
        _LOGGER.error("platform setup failed: error=%s", e)
        return False

    entry.async_on_unload(entry.add_update_listener(async_update_options))

    return True

async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    if unload_ok := await hass.config_entries.async_unload_platforms(entry, PLATFORMS):
        entry_data = hass.data[DOMAIN].pop(entry.entry_id, {})
        for device_id_str, data in entry_data.items():
            # Only device entries are dicts; skip non-dict values like "update_entity"
            if not isinstance(data, dict):
                continue
            coordinator = data.get("coordinator")
            if coordinator:
                coordinator.deactivate()
            stats_coordinator = data.get("cloud_stats_coordinator")
            if stats_coordinator:
                await stats_coordinator.async_shutdown()
            device = data.get("device")
            if device:
                device.close()
    return unload_ok

async def async_update_options(hass: HomeAssistant, entry: ConfigEntry) -> None:
    await hass.config_entries.async_reload(entry.entry_id)

async def async_remove_config_entry_device(
    hass: HomeAssistant,
    config_entry: ConfigEntry,
    device_entry: device_registry.DeviceEntry
) -> bool:
    """Remove a device from the config entry."""
    device_id = None
    for identifier in device_entry.identifiers:
        if identifier[0] == DOMAIN:
            device_id = identifier[1]
            break

    if device_id is None:
        _LOGGER.error("device identifier not found: action=remove")
        return False

    entry_data = hass.data[DOMAIN].get(config_entry.entry_id, {})
    device_data = entry_data.get(str(device_id))

    if device_data:
        device = device_data.get("device")
        if device:
            device.close()
        entry_data.pop(str(device_id), None)

    new_devices = [
        d for d in config_entry.data.get("devices", [])
        if str(d.get(CONF_DEVICE_ID)) != str(device_id)
    ]

    new_data = dict(config_entry.data)
    new_data["devices"] = new_devices

    hass.config_entries.async_update_entry(
        config_entry,
        data=new_data,
    )

    _LOGGER.info("device removed from config entry: device_id=%s", device_id)
    return True
