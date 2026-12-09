"""Native four-slot zero-cold-water schedules for supported LAN heaters."""

import asyncio
from datetime import time
from weakref import WeakKeyDictionary

import voluptuous as vol

from homeassistant.core import HomeAssistant, ServiceCall, SupportsResponse, callback
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers import config_validation as cv, device_registry as dr

from .const import CONF_CONNECTION_TYPE, CONF_SN8, CONNECTION_TYPE_LAN, DOMAIN

SLOT_KEYS = ("appoint_one", "appoint_two", "appoint_three", "appoint_four")
WEEKDAYS = ("sun", "mon", "tue", "wed", "thu", "fri", "sat")


def _rows(status):
    """Return a fresh schedule table only when all four slots are present."""
    rows = [status.get(key) for key in SLOT_KEYS]
    if all(
        isinstance(row, list)
        and len(row) == 7
        and all(type(value) is int and 0 <= value <= 255 for value in row)
        for row in rows
    ):
        return rows
    return None


async def _exchange(hass, controller, command):
    """Wait for a table from the device, bypassing optimistic entity updates."""
    future = hass.loop.create_future()

    @callback
    def resolve(rows):
        if not future.done():
            future.set_result(rows)

    def receive(status, *, poll_location=None):
        if (rows := _rows(status)) is not None:
            hass.loop.call_soon_threadsafe(resolve, rows)

    controller.register_update(receive)
    try:
        async with asyncio.timeout(8):
            await hass.async_add_executor_job(command)
            return await future
    except TimeoutError as err:
        raise HomeAssistantError("The water heater did not return its schedule") from err
    finally:
        controller.remove_update(receive)


def _same_slot(left, right):
    return bool(left[0]) == bool(right[0]) and left[1:] == right[1:]


def _decode(row):
    start = time(row[2], row[3]) if row[2] < 24 and row[3] < 60 else None
    end = time(row[4], row[5]) if row[4] < 24 and row[5] < 60 else None
    return {
        "enabled": bool(row[0]),
        "start": start.isoformat(timespec="minutes") if start is not None else None,
        "end": end.isoformat(timespec="minutes") if end is not None else None,
        "days": [day for index, day in enumerate(WEEKDAYS) if row[6] & (1 << index)],
        "repeat": bool(row[6] & 128),
    }


@callback
def async_setup_schedule_actions(hass: HomeAssistant) -> None:
    """Register actions for reading and writing the appliance schedule."""
    locks = WeakKeyDictionary()

    def find_controller(call):
        device = dr.async_get(hass).async_get(call.data["device_id"])
        if device:
            for domain, identifier in device.identifiers:
                if domain != DOMAIN:
                    continue
                for entry_id in device.config_entries:
                    data = hass.data[DOMAIN].get(entry_id, {}).get(identifier, {})
                    if (
                        data.get(CONF_SN8) == "511018ZV"
                        and data.get(CONF_CONNECTION_TYPE) == CONNECTION_TYPE_LAN
                    ):
                        controller = data["coordinator"].controller
                        if not controller.connected:
                            raise HomeAssistantError("The water heater is offline")
                        return controller
        raise HomeAssistantError("Select a supported Midea gas water heater connected over LAN")

    async def read(controller):
        return await _exchange(
            hass, controller, lambda: controller.refresh_status({"query_type": "predict"})
        )

    async def get_schedule(call: ServiceCall):
        controller = find_controller(call)
        async with locks.setdefault(controller, asyncio.Lock()):
            rows = await read(controller)
        return {"slots": [dict(slot=index, **_decode(row)) for index, row in enumerate(rows, 1)]}

    async def set_schedule(call: ServiceCall):
        data = call.data
        start, end = data.get("start"), data.get("end")
        days = data.get("days")
        if (start is None) != (end is None):
            raise HomeAssistantError("Provide both the start and end time")
        if start is not None:
            duration = (end.hour * 60 + end.minute - start.hour * 60 - start.minute) % 1440
            if start.second or end.second or start.microsecond or end.microsecond or duration < 3:
                raise HomeAssistantError("Use minute precision and a duration of at least three minutes")

        controller = find_controller(call)
        slot = data["slot"] - 1
        async with locks.setdefault(controller, asyncio.Lock()):
            rows = await read(controller)
            row = rows[slot].copy()
            row[0] = 255 if data["enabled"] else 0
            if start is not None:
                row[2:6] = [start.hour, start.minute, end.hour, end.minute]
            if days is not None:
                row[6] = 128 | sum(1 << WEEKDAYS.index(day) for day in set(days))
            if row[0] and (row[2:4] == row[4:6] or not row[6] & 127):
                raise HomeAssistantError("Set a time range and at least one day before enabling this slot")
            if _same_slot(row, rows[slot]):
                return

            command = {SLOT_KEYS[slot]: ",".join(map(str, row))}
            await _exchange(hass, controller, lambda: controller.send_control(command))
            if not _same_slot((await read(controller))[slot], row):
                raise HomeAssistantError("The water heater did not confirm the requested schedule")

    device_schema = {vol.Required("device_id"): cv.string}
    hass.services.async_register(
        DOMAIN, "get_zero_cold_water_schedule", get_schedule,
        schema=vol.Schema(device_schema), supports_response=SupportsResponse.ONLY,
    )
    hass.services.async_register(
        DOMAIN, "set_zero_cold_water_schedule", set_schedule,
        schema=vol.Schema({
            **device_schema,
            vol.Required("slot"): vol.All(vol.Coerce(int), vol.Range(min=1, max=4)),
            vol.Required("enabled"): cv.boolean,
            vol.Optional("start"): cv.time,
            vol.Optional("end"): cv.time,
            vol.Optional("days"): vol.All([vol.In(WEEKDAYS)], vol.Length(min=1)),
        }),
    )
