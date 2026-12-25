"""Cloud runtime device classes.

Provides device objects that mirror the LAN MideaDevice public surface
(data, available, register_update, refresh_status, set_attribute(s),
open/close, device_id and a minimal controller stub) but talk to the
Midea cloud instead of a local TCP connection.
"""

from __future__ import annotations

import asyncio
import logging
from typing import TYPE_CHECKING, Any, Callable

from ..const import DEFAULT_CLOUD_SCAN_INTERVAL
from .expression import ExpressionEvaluator

if TYPE_CHECKING:
    from homeassistant.core import HomeAssistant

    from .cloud import MeijuCloud

from .logger import device_logger

_LOGGER = logging.getLogger(__name__)

# Mark the device unavailable after this many consecutive failed refreshes
FAILURE_THRESHOLD = 2

def build_query_params(query_config: Any) -> dict[str, Any]:
    """Convert a device mapping query entry into a cloud Lua query dict.

    Mirrors the query conversion of the LAN polling loop. Shared with the
    setup-time cloud_v1 probe so probing and polling send identical queries.
    """
    if isinstance(query_config, dict):
        if len(query_config) == 1:
            key = list(query_config.keys())[0]
            key = (
                ",".join([k.strip() for k in key.split(",")])
                if "," in key
                else key
            )
            return {"query_type": key}
        return {}
    if isinstance(query_config, (set, frozenset, list, tuple)):
        if len(query_config) == 1:
            key = list(query_config)[0]
            key = (
                ",".join([k.strip() for k in key.split(",")])
                if "," in key
                else key
            )
            return {"query_type": key}
    return {}


class _CloudControllerStub:
    """Minimal controller stand-in so coordinator code can read .ip."""

    def __init__(self) -> None:
        self.ip = ""

    @property
    def connected(self) -> bool:
        return True


class BaseCloudDevice:
    """Base class for cloud-backed devices.

    Mirrors the public surface of the LAN MideaDevice so the coordinator
    and entity layers can consume it unchanged.
    """

    def __init__(
        self,
        hass: HomeAssistant,
        cloud: MeijuCloud,
        appliance_code: int,
        device_id: int,
        device_type: int,
        device_name: str,
        device_mapping: dict[str, Any] | None = None,
        scan_interval: int = DEFAULT_CLOUD_SCAN_INTERVAL,
    ) -> None:
        self._hass = hass
        self._cloud = cloud
        self._appliance_code = appliance_code
        self._device_id = device_id
        self._device_type = device_type
        self._device_name = device_name
        self._logger = device_logger(_LOGGER, device_name, device_id)
        self._mapping = device_mapping or {}
        self._scan_interval = max(1, int(scan_interval))
        self._data: dict[str, Any] = {}
        self._available = False
        self._callbacks: list[Callable[[], None]] = []
        self._controller = _CloudControllerStub()
        self._poll_task: asyncio.Task | None = None
        self._refresh_tasks: set[asyncio.Task] = set()
        self._consecutive_failures = 0
        self._first_refresh_done = False

    @property
    def device_id(self) -> int:
        return self._device_id

    @property
    def device_type(self) -> int:
        return self._device_type

    @property
    def device_name(self) -> str:
        return self._device_name

    @property
    def appliance_code(self) -> int:
        return self._appliance_code

    @property
    def available(self) -> bool:
        return self._available

    @property
    def data(self) -> dict[str, Any]:
        return self._data

    @property
    def controller(self) -> _CloudControllerStub:
        """Minimal controller stub (cloud devices have no LAN address)."""
        return self._controller

    def register_update(self, callback: Callable[[], None]) -> None:
        """Register a callback invoked on every data update."""
        if callback not in self._callbacks:
            self._callbacks.append(callback)

    def open(self) -> None:
        """Start the polling loop on the Home Assistant event loop."""
        self._hass.loop.call_soon_threadsafe(self._async_open)

    def close(self) -> None:
        """Stop the polling loop and any pending refresh tasks."""
        self._hass.loop.call_soon_threadsafe(self._async_close)

    def _async_open(self) -> None:
        if self._poll_task is None and not self._hass.is_stopping:
            self._poll_task = self._hass.loop.create_task(self._polling_loop())

    def _async_close(self) -> None:
        if self._poll_task is not None:
            self._poll_task.cancel()
            self._poll_task = None
        for task in self._refresh_tasks:
            task.cancel()
        self._refresh_tasks.clear()

    async def _polling_loop(self) -> None:
        """Periodically refresh device state from the cloud."""
        # Back off while the device is unavailable (e.g. cloud login failing) so
        # repeated requests cannot turn into a login/relogin storm.
        interval = self._scan_interval
        while True:
            try:
                await self.async_refresh()
            except asyncio.CancelledError:
                raise
            except Exception as e:
                self._logger.error(
                    "polling refresh failed: device_id=%s error=%s",
                    self._device_id,
                    e,
                )
            if self._available:
                interval = self._scan_interval
            else:
                interval = min(max(interval * 2, self._scan_interval), 300)
            await asyncio.sleep(interval)

    def refresh_status(self, query: dict | None = None) -> None:
        """Schedule an async refresh; safe to call from any thread."""
        self._schedule_async(self.async_refresh(query))

    def _schedule_async(self, coro) -> None:
        """Schedule a coroutine on the Home Assistant event loop."""

        def _start() -> None:
            task = self._hass.loop.create_task(coro)
            self._refresh_tasks.add(task)
            task.add_done_callback(self._refresh_tasks.discard)

        try:
            running_loop = asyncio.get_running_loop()
        except RuntimeError:
            running_loop = None
        if running_loop is self._hass.loop:
            _start()
        else:
            self._hass.loop.call_soon_threadsafe(_start)

    async def async_refresh(self, query: dict | None = None) -> None:
        """Refresh device state from the cloud (implemented by subclasses)."""
        raise NotImplementedError

    def set_attribute(self, attr: str, value: Any) -> None:
        """Set a single attribute (implemented by subclasses)."""
        raise NotImplementedError

    def set_attributes(self, controls: dict[str, Any]) -> None:
        """Set multiple attributes (implemented by subclasses)."""
        raise NotImplementedError

    def _register_refresh_success(self, status: dict[str, Any] | None = None) -> None:
        """Merge refreshed status, track availability and notify callbacks."""
        self._consecutive_failures = 0
        if status:
            self._data.update(status)
        if not self._available:
            self._available = True
            self._logger.info(
                "device online: device_id=%s", self._device_id
            )
        self._notify_update()

    def _register_refresh_failure(self) -> None:
        """Track a failed refresh and mark the device offline when repeated."""
        self._consecutive_failures += 1
        if self._available and self._consecutive_failures >= FAILURE_THRESHOLD:
            self._available = False
            self._logger.warning(
                "device offline: device_id=%s consecutive_failures=%s",
                self._device_id,
                self._consecutive_failures,
            )
            self._notify_update()

    def _apply_local_update(self, updates: dict[str, Any]) -> None:
        """Optimistically merge control values into local state and notify."""
        if not updates:
            return
        self._data.update(updates)
        self._notify_update()

    def _notify_update(self) -> None:
        for callback in self._callbacks:
            try:
                callback()
            except Exception as e:
                self._logger.error(
                    "update callback failed: device_id=%s error=%s",
                    self._device_id,
                    e,
                )


class CloudV2Device(BaseCloudDevice):
    """Device backed by the Meiju cloud Thing Model V2 API.

    Status data is the dict of thing property name -> value returned by
    query_thing_properties; entity configs read thing_key paths.
    """

    def __init__(
        self,
        hass: HomeAssistant,
        cloud: MeijuCloud,
        appliance_code: int,
        device_id: int,
        device_type: int,
        device_name: str,
        device_mapping: dict[str, Any] | None = None,
        scan_interval: int = DEFAULT_CLOUD_SCAN_INTERVAL,
    ) -> None:
        super().__init__(
            hass=hass,
            cloud=cloud,
            appliance_code=appliance_code,
            device_id=device_id,
            device_type=device_type,
            device_name=device_name,
            device_mapping=device_mapping,
            scan_interval=scan_interval,
        )
        # Reverse maps built from the entity configs: attribute -> thing_key
        # and attribute -> (module_code, action_code)
        self._attr_to_thing: dict[str, str] = {}
        self._attr_to_action: dict[str, tuple[str, str]] = {}
        # attribute -> (thing_key, field) for nested object properties
        self._attr_to_field: dict[str, tuple[str, str]] = {}
        # attributes whose Thing property is a bool (switch platform)
        self._bool_attrs: set[str] = set()
        # (entity_key, section, field, list_match) for REST section sensors
        self._section_sensors: list[tuple[str, str, str | None, dict | None]] = []
        self._section_endpoints: dict[str, str] = dict(
            self._mapping.get("specific_endpoints") or {}
        )
        # attribute -> (module_code, actions, target_position_key)
        self._attr_to_cover: dict[
            str, tuple[str, dict[str, str], str | None]
        ] = {}
        self._collect_thing_maps(self._mapping.get("entities") or {})
        self._collect_v2_extras(self._mapping.get("entities") or {})

    def _collect_thing_maps(self, entities: Any) -> None:
        """Walk entity configs collecting attribute to thing_key/action maps."""

        def _walk(node: Any, key: str | None = None) -> None:
            if isinstance(node, dict):
                attr = node.get("attribute") or key
                if attr:
                    thing_key = node.get("thing_key")
                    if (
                        thing_key is None
                        and isinstance(attr, str)
                        and "." in attr
                        and not node.get("action_code")
                        and not node.get("module_code")
                    ):
                        # Dotted entity keys are Thing property paths by default.
                        thing_key = attr
                    if thing_key:
                        self._attr_to_thing[attr] = thing_key
                    thing_action = node.get("thing_action")
                    if thing_action:
                        action = self._parse_thing_action(thing_action)
                        if action:
                            self._attr_to_action[attr] = action
                # Cover-style configs dispatch control values as Thing
                # actions (module_code + actions) plus an optional target
                # position property.
                module_code = node.get("module_code")
                actions = node.get("actions")
                if module_code and isinstance(actions, dict) and actions:
                    target_key = node.get("target_position_key")
                    entry = (
                        str(module_code),
                        {str(k): str(v) for k, v in actions.items()},
                        target_key,
                    )
                    state_key = node.get("attribute") or key
                    if state_key:
                        self._attr_to_cover[str(state_key)] = entry
                    position_key = node.get("position_key")
                    if position_key:
                        self._attr_to_cover[str(position_key)] = entry
                for child_key, value in node.items():
                    _walk(value, child_key)
            elif isinstance(node, (list, tuple)):
                for item in node:
                    _walk(item)

        _walk(entities)

    def _collect_v2_extras(self, entities: Any) -> None:
        """Collect cloud_v2 specific maps: nested fields, bools, sections, lights."""
        for platform, configs in (entities or {}).items():
            plat = str(getattr(platform, "value", platform)).lower()
            for entity_key, node in (configs or {}).items():
                if not isinstance(node, dict):
                    continue
                attr = node.get("attribute") or entity_key
                if attr:
                    thing_key = node.get("thing_key")
                    field = node.get("field")
                    if thing_key and field:
                        self._attr_to_field[attr] = (thing_key, field)
                    if plat in ("switch", "lock"):
                        # Lock entities send the generic "on"/"off" rationale
                        # strings too, but Thing properties are real booleans.
                        self._bool_attrs.add(attr)
                if node.get("section") and entity_key:
                    self._section_sensors.append(
                        (
                            str(entity_key),
                            str(node["section"]),
                            node.get("field"),
                            node.get("list_match"),
                        )
                    )
                # Dict-style options (grouped controls) write raw Thing
                # properties that have no entity of their own, e.g. a noise
                # preset sending autoModeSelection + wind speed offset.
                options = node.get("options")
                if isinstance(options, dict):
                    for option_value in options.values():
                        if not isinstance(option_value, dict):
                            continue
                        for option_key, value in option_value.items():
                            if isinstance(value, (bool, int, float, str)):
                                self._attr_to_thing.setdefault(
                                    str(option_key), str(option_key)
                                )
                # Thing-style light configs use raw thing keys directly.
                for key_name in ("power_key", "brightness_key", "effect_key"):
                    thing_key = node.get(key_name)
                    if isinstance(thing_key, str):
                        self._attr_to_thing[thing_key] = thing_key
                        if key_name == "power_key":
                            self._bool_attrs.add(thing_key)

    @staticmethod
    def _extract_rest_value(
        raw: Any,
        field: str | None,
        list_match: dict | None,
    ) -> Any:
        """Extract a field from REST section data (dict or matched list item)."""
        if not field:
            return raw
        if isinstance(raw, list):
            if list_match:
                for item in raw:
                    if isinstance(item, dict) and all(
                        item.get(k) == v for k, v in list_match.items()
                    ):
                        return item.get(field)
                return None
            return None
        if isinstance(raw, dict):
            return raw.get(field)
        return None

    @staticmethod
    def _parse_thing_action(thing_action: Any) -> tuple[str, str] | None:
        """Parse a thing_action config into (module_code, action_code)."""
        if isinstance(thing_action, dict):
            module_code = thing_action.get("module") or thing_action.get("module_code")
            action_code = thing_action.get("action") or thing_action.get("action_code")
            if module_code and action_code:
                return (str(module_code), str(action_code))
        elif isinstance(thing_action, (list, tuple)) and len(thing_action) == 2:
            return (str(thing_action[0]), str(thing_action[1]))
        return None

    async def async_refresh(self, query: dict | None = None) -> None:
        """Refresh state by querying Thing properties."""
        properties = None
        if query:
            # Explicit query maps attribute names to thing properties
            properties = [
                self._attr_to_thing[attr]
                for attr in query
                if attr in self._attr_to_thing
            ] or None
        status = await self._cloud.query_thing_properties(
            self._appliance_code, properties
        )
        if status is None:
            self._register_refresh_failure()
            return

        # Fetch device-specific REST sections (e.g. fish-tank dashboards).
        sections: dict[str, Any] = {}
        for section, endpoint in self._section_endpoints.items():
            try:
                data = await self._cloud.get_specific_data(
                    self._appliance_code, endpoint
                )
            except Exception as e:
                self._logger.debug(
                    "specific endpoint failed: device_id=%s section=%s error=%s",
                    self._device_id, section, e,
                )
                data = None
            if data is not None:
                sections[section] = data

        # Flatten nested object properties into dotted keys so entities can
        # read e.g. fishTank.silentTimeConfig.startTime directly.
        flat: dict[str, Any] = {}
        for key, value in status.items():
            if isinstance(value, dict):
                for sub_key, sub_value in value.items():
                    if isinstance(sub_value, (str, int, float, bool)):
                        flat[f"{key}.{sub_key}"] = sub_value

        # Extract REST section sensor values into flat entity keys.
        for entity_key, section, field, list_match in self._section_sensors:
            raw = sections.get(section)
            if raw is None:
                continue
            value = self._extract_rest_value(raw, field, list_match)
            if value is not None:
                flat[entity_key] = value

        merged: dict[str, Any] = dict(status)
        merged.update(flat)
        merged.update(sections)

        # Alias thing keys back to attribute names so entities configured
        # with attribute + thing_key can read values by their attribute name.
        # Nested-object attributes (thing_key + field) must be aliased first:
        # their thing_key is also registered in _attr_to_thing and points at
        # the whole object, so aliasing that first would put the raw dict on
        # the attribute and the dotted leaf value would never be picked up.
        for attr, (thing_key, field) in self._attr_to_field.items():
            dotted = f"{thing_key}.{field}"
            if dotted in merged and attr not in merged:
                merged[attr] = merged[dotted]
        for attr, thing_key in self._attr_to_thing.items():
            if thing_key in merged and attr not in merged:
                merged[attr] = merged[thing_key]

        self._register_refresh_success(merged)

    def set_attribute(self, attr: str, value: Any) -> None:
        """Set a single attribute via the Thing Model API."""
        self.set_attributes({attr: value})

    def trigger_thing_action(
        self,
        module_code: str,
        action_code: str,
        body: dict[str, Any] | None = None,
    ) -> None:
        """Trigger a Thing Model action (e.g. manual feed)."""
        self._schedule_async(
            self._cloud.perform_thing_action(
                self._appliance_code, module_code, action_code, body
            )
        )

    def set_attributes(self, controls: dict[str, Any]) -> None:
        """Set multiple attributes; properties are merged into one request."""
        properties: dict[str, Any] = {}
        action_calls: list[tuple[str, str, dict[str, Any]]] = []
        optimistic: dict[str, Any] = {}
        for attr, value in (controls or {}).items():
            cover = self._attr_to_cover.get(attr)
            if cover:
                module_code, actions, target_key = cover
                if isinstance(value, str) and value in actions:
                    action_calls.append((module_code, actions[value], {}))
                    optimistic[attr] = value
                elif (
                    target_key
                    and isinstance(value, (int, float))
                    and not isinstance(value, bool)
                    and 0 <= value <= 100
                ):
                    position = int(value)
                    properties[target_key] = position
                    optimistic[attr] = position
                else:
                    self._logger.debug(
                        "unmapped cover value: device_id=%s attribute=%s value=%r",
                        self._device_id,
                        attr,
                        value,
                    )
                continue
            nested = self._attr_to_field.get(attr)
            if nested:
                # Object property: merge the field into the current object
                # so sibling fields (e.g. endTime) are preserved.
                thing_key, field = nested
                current = self._data.get(thing_key)
                obj = dict(current) if isinstance(current, dict) else {}
                obj[field] = value
                properties[thing_key] = obj
                optimistic[thing_key] = obj
                optimistic[f"{thing_key}.{field}"] = value
                continue
            thing_key = self._attr_to_thing.get(attr)
            if thing_key:
                # Bool Thing properties need real booleans, not rationale
                # strings like "on"/"off" sent by the generic switch layer.
                if attr in self._bool_attrs and isinstance(value, str):
                    value = value.lower() in ("on", "1", "true")
                properties[thing_key] = value
                optimistic[thing_key] = value
                continue
            action = self._attr_to_action.get(attr)
            if action:
                module_code, action_code = action
                # TODO: the odm reference builds richer action bodies per
                # entity config; only the simple form is supported here.
                action_calls.append((module_code, action_code, {attr: value}))
                optimistic[attr] = value
        if not properties and not action_calls:
            return
        # Optimistic local update so entities react immediately
        self._apply_local_update(optimistic)
        self._schedule_async(self._async_send_controls(properties, action_calls))

    async def _async_send_controls(
        self,
        properties: dict[str, Any],
        action_calls: list[tuple[str, str, dict[str, Any]]],
    ) -> None:
        # The Thing API rejects a batch body ("物模型参数校验失败"), so every
        # property is written with its own PUT.
        for key, value in properties.items():
            if not await self._cloud.set_thing_properties(
                self._appliance_code, {key: value}
            ):
                self._logger.warning(
                    "set thing properties failed: device_id=%s property=%s value=%s",
                    self._device_id,
                    key,
                    value,
                )
        for module_code, action_code, body in action_calls:
            response = await self._cloud.perform_thing_action(
                self._appliance_code, module_code, action_code, body
            )
            if response is None:
                self._logger.warning(
                    "perform thing action failed: device_id=%s module=%s action=%s",
                    self._device_id,
                    module_code,
                    action_code,
                )


class CloudV1Device(BaseCloudDevice):
    """Device backed by the Meiju cloud Lua endpoints.

    Status keys are identical to the LAN device because the cloud runs the
    same Lua protocol, so controls use the same status keys and are sent
    through /mjl/v1/device/lua/control.
    """

    def __init__(
        self,
        hass: HomeAssistant,
        cloud: MeijuCloud,
        appliance_code: int,
        device_id: int,
        device_type: int,
        device_name: str,
        device_mapping: dict[str, Any] | None = None,
        scan_interval: int = DEFAULT_CLOUD_SCAN_INTERVAL,
        sn: str = "",
        sn8: str = "",
        subtype: int = 0,
        model_number: str | int = 0,
        manufacturer_code: str = "0000",
        category: str = ""
    ) -> None:
        super().__init__(
            hass=hass,
            cloud=cloud,
            appliance_code=appliance_code,
            device_id=device_id,
            device_type=device_type,
            device_name=device_name,
            device_mapping=device_mapping,
            scan_interval=scan_interval,
        )
        self._initial_query = list(self._mapping.get("initial_query") or [{}])
        self._polling_query = list(
            self._mapping.get("polling_query") or self._initial_query
        )
        self._default_values = dict(self._mapping.get("default_values") or {})
        self._centralized = list(self._mapping.get("centralized") or [])
        self._expression_evaluator = ExpressionEvaluator(
            self._mapping.get("calculate")
        )

    @staticmethod
    def _build_query_params(query_config: Any) -> dict[str, Any]:
        """Convert a mapping query entry into a cloud Lua query dict."""
        return build_query_params(query_config)

    def _apply_status_logic(self, status: dict[str, Any]) -> dict[str, Any]:
        """Apply default values and calculations over the merged state."""
        new_data = self._data.copy()
        new_data.update(status)
        for key, value in self._default_values.items():
            if key not in new_data:
                new_data[key] = value
        # TODO: port DeviceLogicHandler special handling (D9/E3) if the
        # cloud status responses require it.
        return self._expression_evaluator.apply_calculations(new_data)

    async def async_refresh(self, query: dict | None = None) -> None:
        """Refresh status via the cloud Lua query endpoint."""
        if query is not None:
            queries = [query]
        else:
            queries = (
                self._initial_query
                if not self._first_refresh_done
                else self._polling_query
            )
        any_success = False
        for query_config in queries:
            query_params = self._build_query_params(query_config)
            status = None
            try:
                status = await self._cloud.get_device_status(
                    self._appliance_code,
                    query_params,
                    context=self._device_name,
                )
            except Exception as e:
                self._logger.warning(
                    "status query error: device_id=%s query=%s error=%s",
                    self._device_id,
                    query_params,
                    e,
                )
            if status and "message" not in status:
                self._register_refresh_success(self._apply_status_logic(status))
                any_success = True
        self._first_refresh_done = True
        if not any_success:
            self._register_refresh_failure()

    def set_attribute(self, attr: str, value: Any) -> None:
        """Send a single control through the cloud Lua endpoint."""
        self.set_attributes({attr: value})

    def set_attributes(self, controls: dict[str, Any]) -> None:
        """Send controls through the Meiju cloud Lua endpoint."""
        if controls:
            self._schedule_async(self._async_send_controls(controls))

    async def _async_send_controls(self, controls: dict[str, Any]) -> None:
        """Send a control command and reflect the result optimistically."""
        control = dict(controls)
        # Devices with centralised keys need the remaining keys to stay in
        # sync with the current state (same behaviour as the LAN device).
        for key in self._centralized:
            if key in control:
                continue
            if key in self._data:
                control[key] = self._data[key]
        control = self._expression_evaluator.apply_set_calculations(control)
        try:
            ok = await self._cloud.send_device_control(
                self._appliance_code,
                control=control,
                status=self._data,
                context=self._device_name,
            )
        except Exception as e:
            self._logger.warning(
                "control failed: device_id=%s controls=%s error=%s",
                self._device_id,
                control,
                e,
            )
            return
        if ok:
            merged = dict(self._data)
            merged.update(control)
            self._apply_local_update(
                self._expression_evaluator.apply_calculations(merged)
            )
        else:
            self._logger.warning(
                "control rejected: device_id=%s controls=%s",
                self._device_id,
                control,
            )
