"""COLMO central air conditioner protocol adaptations."""
from copy import deepcopy

from homeassistant.components.binary_sensor import BinarySensorDeviceClass
from homeassistant.const import EntityCategory, Platform

COLMO_TURING_SN8 = frozenset({"22396963", "22396965", "22396969"})

def with_native_mode_conflict(mapping: dict) -> dict:
    """Expose the OEM run_status conflict bit while preserving the selected base mapping."""
    result = deepcopy(mapping)
    for key in ("initial_query", "polling_query"):
        queries = result.setdefault(key, [])
        if {"run_status"} not in queries:
            queries.append({"run_status"})
    result["entities"].setdefault(Platform.BINARY_SENSOR, {})["mode_conflict"] = {
        "device_class": BinarySensorDeviceClass.PROBLEM,
        "entity_category": EntityCategory.DIAGNOSTIC,
        "rationale": [0, 1],
        "strict_rationale": True,
    }
    return result
