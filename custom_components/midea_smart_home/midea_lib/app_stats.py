"""App plugin statistics fetchers.

These statistics are only available from the Midea App plugin endpoints, so
they are fetched independently of the LAN device state.  The same fetchers
work for LAN, cloud v1 and cloud v2 connected devices.
"""
from __future__ import annotations

import logging
from datetime import date, datetime, timedelta
from typing import Any
from uuid import uuid4

_LOGGER = logging.getLogger(__name__)

# Device types that expose cloud statistics.
CLOUD_STATS_DEVICE_TYPES = frozenset({0xB6, 0xAC, 0xD9, 0xDB, 0xE1, 0xE3})
COLMO_FILTER_SN8 = frozenset({"22396963", "22396965", "22396969"})

# T0xD9 covers single, double and three-drum washers that share the same
# device type, so only the model numbers verified to return per-drum series
# from the cloud endpoints are enabled, grouped by drum count.
_D9_TWO_DRUM_STATS_MODELS = frozenset({13368})
_D9_THREE_DRUM_STATS_MODELS = frozenset({13363})

# App plugin aliases (appended to the cloud proxy base url).
_RANGE_HOOD_API = "/cfhrs/b6/v1/api"
_AC_ELEC_API = "/jykt/bluetooth/control/queryElec"
_DISHWASHER_API = "/cfhrs/e1/v1/api"
_GAS_WATER_HEATER_API = "/cfhrs/e3/v1/api"
_WASH_CONSUMPTION_API = (
    "/xyj/h5/washConsumption/energy/v1/consumption/get{period}Consumption"
)
_WASH_WATERPOWER_API = (
    "/xyj/h5/washConsumption/api/v1/waterpower/get{period}Consumption"
)

# Defaults used by the washing machine consumption endpoint.
_WASH_DEFAULT_CATEGORY = "DB"
_WASH_DEFAULT_PROJECT_NO = "13153"
_WASH_WATERPOWER_PROJECT_NO = "12614"

# Compound (two/three-drum) washers report one consumption series per drum and
# expect the app category plus a sub category on every request.
_D9_CATEGORY = "D9"
_D9_SUB_CATEGORY = "DB"
_D9_DEFAULT_LOCATIONS = {"bottom": 2, "left": 3, "right": 4}
_D9_SUFFIXES = {"bottom": "_b", "left": "_l", "right": "_r"}
_D9_PROJECT_CACHE: dict[str, str] = {}

# The gas water heater report carries month-to-date series (31 values), week
# series (7 values) on models that do not report the full month, and a 12 month
# series where the last value is the current month.
_E3_DAILY_SERIES_LENGTH = 31
_E3_WEEK_SERIES_LENGTH = 7
_E3_MONTHLY_SERIES_LENGTH = 12

def is_cloud_stats_supported(
    device_type: int,
    model_number: int | str = 0,
) -> bool:
    """Return whether cloud statistics are available for a device.

    T0xD9 maps single, double and three-drum washers, so the compound models
    that report per-drum series are enabled by model number.
    """
    if device_type not in CLOUD_STATS_DEVICE_TYPES:
        return False
    if device_type != 0xD9:
        return True
    try:
        model = int(model_number)
    except (TypeError, ValueError):
        return False
    return (
        model in _D9_TWO_DRUM_STATS_MODELS
        or model in _D9_THREE_DRUM_STATS_MODELS
    )

def _plugin_result(response: dict | None, code_key: str) -> Any:
    """Return the result payload when the plugin response reports success."""
    if not isinstance(response, dict):
        return None
    code = response.get(code_key)
    if code is None:
        for key in ("code", "retCode", "errCode", "errorCode"):
            if key in response:
                code = response[key]
                break
    if code is not None and str(code) != "0":
        return None
    result = response.get("result")
    return result if result is not None else response.get("data")

def _find_item(items: Any, key: str, value: str) -> dict | None:
    """Return the first dict in a list whose key matches value."""
    if not isinstance(items, list):
        return None
    for item in items:
        if isinstance(item, dict) and str(item.get(key)) == value:
            return item
    return None

def _to_float(value: Any) -> float | None:
    if value is None or value == "":
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None

def _sum_field(items: list, key: str) -> float | None:
    """Sum a numeric field over a list of dicts."""
    total = None
    for item in items:
        if not isinstance(item, dict):
            continue
        value = _to_float(item.get(key))
        if value is not None:
            total = (total or 0.0) + value
    return total

def _parse_series(value: Any, length: int) -> tuple[float, ...]:
    """Parse a comma separated numeric series, keeping the newest entries."""
    if not isinstance(value, str):
        return ()
    parts = value.split(",")
    if len(parts) < length:
        return ()
    try:
        return tuple(float(part) for part in parts[-length:])
    except ValueError:
        return ()

def _latest_daily_value(result: dict, monthly_key: str, weekly_key: str) -> float | None:
    """Return the newest value of a daily series."""
    series = _parse_series(result.get(monthly_key), _E3_DAILY_SERIES_LENGTH)
    if not series:
        series = _parse_series(result.get(weekly_key), _E3_WEEK_SERIES_LENGTH)
    return series[-1] if series else None

def _latest_monthly_value(result: dict, key: str) -> float | None:
    """Return the current month value of a monthly series."""
    series = _parse_series(result.get(key), _E3_MONTHLY_SERIES_LENGTH)
    return series[-1] if series else None

async def _fetch_range_hood(cloud, appliance_code, sn8: str) -> dict[str, Any]:
    """Fetch range hood cleanliness percentages."""
    response = await cloud.app_plugin_request(
        _RANGE_HOOD_API,
        {
            "msg": "getDirty",
            "params": {
                "task": [],
                "applianceId": str(appliance_code),
                "platform": sn8,
            }
        }
    )
    result = _plugin_result(response, "retCode")
    if not isinstance(result, dict):
        return {}
    return {
        "fan_cleanliness": _to_float(result.get("fanDirtyPercent")),
        "oil_box_cleanliness": _to_float(result.get("oilBoxDirtyPercent")),
        "filter_cleanliness": _to_float(result.get("netDirtyPercent")),
    }

async def _fetch_air_conditioner(
    cloud, appliance_code, today: date
) -> dict[str, Any]:
    """Fetch yesterday/month/year energy consumption for an air conditioner."""
    stats: dict[str, Any] = {}
    # The cloud only finalises a day's consumption after midnight, so today is
    # always reported as 0 while the day is still running.  Expose the latest
    # completed day instead, and query the week that contains it so the value is
    # still found on Mondays.
    yesterday = today - timedelta(days=1)
    for stat_type in (1, 2, 3):
        response = await cloud.app_plugin_request(
            _AC_ELEC_API,
            {
                "applianceId": str(appliance_code),
                "type": stat_type,
                "date": (yesterday if stat_type == 1 else today).isoformat(),
            },
        )
        result = _plugin_result(response, "errCode")
        if not isinstance(result, dict):
            continue
        if stat_type == 1:
            # type 1 is the current week: pick yesterday's entry.
            item = _find_item(result.get("elecDetails"), "key", yesterday.isoformat())
            value = _to_float(item.get("value")) if item else None
            if value is not None:
                stats["yesterday_energy_consumption"] = value
        else:
            value = _to_float(result.get("totalValue"))
            if value is not None:
                stats[
                    "monthly_energy_consumption"
                    if stat_type == 2
                    else "yearly_energy_consumption"
                ] = value
    return stats

async def _fetch_gas_water_heater(cloud, appliance_code) -> dict[str, Any]:
    """Fetch today/month water and gas usage for a gas water heater."""
    response = await cloud.app_plugin_request(
        _GAS_WATER_HEATER_API,
        {
            "msg": "dayReportV2",
            "params": {"applianceId": str(appliance_code)},
        },
    )
    result = _plugin_result(response, "retCode")
    if not isinstance(result, dict):
        return {}
    return {
        "today_water_consumption": _latest_daily_value(
            result, "hotwaterUsem", "hotwaterUse7"
        ),
        "today_gas_consumption": _latest_daily_value(result, "gasUsem", "gasUse7"),
        "monthly_water_consumption": _latest_monthly_value(result, "hotwaterUsey"),
        "monthly_gas_consumption": _latest_monthly_value(result, "gasUsey"),
    }

async def _fetch_dishwasher(cloud, appliance_code, today: date) -> dict[str, Any]:
    """Fetch today/week/month/year water and energy usage for a dishwasher."""
    uid = str(cloud.iot_user_id or cloud.uid or "")
    common = {
        "applianceId": str(appliance_code),
        "userId": uid,
        "authUserId": uid,
    }
    stats: dict[str, Any] = {}
    for query_type, prefix in (
        ("week", "weekly"),
        ("month", "monthly"),
        ("year", "yearly"),
    ):
        response = await cloud.app_plugin_request(
            _DISHWASHER_API,
            {
                "msg": "WaterDisherConsumptionV2",
                "params": {**common, "queryType": query_type},
            },
        )
        result = _plugin_result(response, "retCode")
        if not isinstance(result, dict):
            continue
        entries = result.get("data")
        if not isinstance(entries, list):
            continue
        if query_type == "month":
            # In the month report xTime is the day of the month.
            entry = _find_item(entries, "xTime", str(today.day))
            if entry:
                stats["today_water_consumption"] = _to_float(entry.get("yWater"))
                stats["today_energy_consumption"] = _to_float(
                    entry.get("yElectricity")
                )
        water = _sum_field(entries, "yWater")
        energy = _sum_field(entries, "yElectricity")
        if water is not None:
            stats[f"{prefix}_water_consumption"] = water
        if energy is not None:
            stats[f"{prefix}_energy_consumption"] = energy
    return stats

def _wash_body(
    appliance_code,
    uid: str | None,
    category: str,
    project_no: str,
    query_time: str,
    location: int | None = None,
    sub_category: str = "",
) -> dict[str, Any]:
    """Build the request body shared by the wash consumption endpoints.

    The consumption service identifies the user by the numeric IoT user id;
    the account uid (a GUID) is rejected as "no permission for this device".
    """
    body = {
        "stamp": datetime.now().strftime("%Y%m%d%H%M%S"),
        "reqId": str(uuid4()),
        "requestId": str(uuid4()),
        "activityId": "xxxxxx",
        "userId": str(uid or ""),
        "applianceId": str(appliance_code),
        "category": category,
        "project_no": str(project_no),
        "queryTime": query_time,
    }
    if location is not None:
        body["location"] = location
    if sub_category:
        body["sub_category"] = sub_category
    return body

async def _fetch_wash_period(
    cloud,
    appliance_code,
    uid,
    category,
    project_no,
    period: str,
    query_time: str,
    location: int | None = None,
    sub_category: str = "",
) -> list[dict]:
    response = await cloud.app_plugin_request(
        _WASH_CONSUMPTION_API.format(period=period),
        _wash_body(
            appliance_code, uid, category, project_no, query_time,
            location, sub_category,
        ),
        sign_request=False,
    )
    result = _plugin_result(response, "errorCode")
    return result if isinstance(result, list) else []

async def _fetch_washing_machine(
    cloud,
    appliance_code,
    today: date,
    category: str,
    project_no: str,
) -> dict[str, Any]:
    """Fetch today/week/month energy and water usage for a washing machine."""
    return await _wash_stats(
        cloud, appliance_code, cloud.iot_user_id or cloud.uid,
        category, project_no, today,
    )

async def _wash_stats(
    cloud,
    appliance_code,
    uid,
    category,
    project_no,
    today: date,
    suffix: str = "",
    location: int | None = None,
    sub_category: str = "",
) -> dict[str, Any]:
    """Collect today/week/month usage, appending ``suffix`` to every key."""
    today_str = today.isoformat()
    kwargs = {"location": location, "sub_category": sub_category}
    stats: dict[str, Any] = {}

    day_item = _find_item(
        await _fetch_wash_period(
            cloud, appliance_code, uid, category, project_no, "Day", today_str,
            **kwargs,
        ),
        "day",
        today_str,
    )
    if day_item:
        for source, target in (
            ("dayPower", "today_energy_consumption"),
            ("dayWater", "today_water_consumption"),
        ):
            value = _to_float(day_item.get(source))
            if value is not None:
                stats[target + suffix] = value

    week_items = await _fetch_wash_period(
        cloud, appliance_code, uid, category, project_no, "Week", today_str,
        **kwargs,
    )
    week_item = next(
        (
            item
            for item in week_items
            if isinstance(item, dict)
            and str(item.get("weekStart")) <= today_str <= str(item.get("weekEnd"))
        ),
        None,
    )
    if week_item:
        for source, target in (
            ("weekPower", "weekly_energy_consumption"),
            ("weekWater", "weekly_water_consumption"),
        ):
            value = _to_float(week_item.get(source))
            if value is not None:
                stats[target + suffix] = value

    month_item = _find_item(
        await _fetch_wash_period(
            cloud, appliance_code, uid, category, project_no, "Month", today_str,
            **kwargs,
        ),
        "month",
        today.strftime("%Y-%m"),
    )
    if month_item:
        for source, target in (
            ("monthPower", "monthly_energy_consumption"),
            ("monthWater", "monthly_water_consumption"),
        ):
            value = _to_float(month_item.get(source))
            if value is not None:
                stats[target + suffix] = value

    return stats

async def _d9_project_no(cloud, appliance_code, project_no: str) -> str:
    """Resolve the project number expected by the compound washer API.

    The API rejects the default wash project numbers; the app sends the
    model number instead, which LAN-only entries may not have stored.
    """
    if project_no:
        return project_no
    code = str(appliance_code)
    if code in _D9_PROJECT_CACHE:
        return _D9_PROJECT_CACHE[code]
    project_no = str(await cloud.get_project_no(appliance_code) or "")
    if not project_no:
        appliances = await cloud.list_appliances(None) or {}
        for key, info in appliances.items():
            if str(key) == code:
                project_no = str((info or {}).get("model_number") or "")
                break
    if project_no:
        _D9_PROJECT_CACHE[code] = project_no
    return project_no

async def _fetch_compound_washer(
    cloud,
    appliance_code,
    today: date,
    drum_locations: dict[str, int] | None,
    project_no: str,
) -> dict[str, Any]:
    """Fetch per-drum energy and water usage for a compound washer."""
    locations = drum_locations or _D9_DEFAULT_LOCATIONS
    project_no = await _d9_project_no(cloud, appliance_code, project_no)
    stats: dict[str, Any] = {}
    for drum, location in locations.items():
        suffix = _D9_SUFFIXES.get(drum)
        if suffix is None:
            continue
        stats.update(
            await _wash_stats(
                cloud,
                appliance_code,
                cloud.iot_user_id or cloud.uid,
                _D9_CATEGORY,
                project_no,
                today,
                suffix=suffix,
                location=location,
                sub_category=_D9_SUB_CATEGORY,
            )
        )
    return stats

def _wash_waterpower_body(
    appliance_code,
    uid: str | None,
    category: str,
    project_no: str,
) -> dict[str, Any]:
    """Build the common request body for waterpower consumption endpoints."""
    return {
        "stamp": datetime.now().strftime("%Y%m%d%H%M%S"),
        "reqId": str(uuid4()),
        "requestId": str(uuid4()),
        "activityId": "xxxxxx",
        "userId": str(uid or ""),
        "applianceId": str(appliance_code),
        "category": category,
        "project_no": str(project_no),
    }

async def _fetch_washing_machine_waterpower(
    cloud,
    appliance_code,
    today: date,
    category: str,
    project_no: str,
) -> dict[str, Any]:
    """Fetch consumption for washers using the waterpower API variant."""
    uid = cloud.iot_user_id or cloud.uid
    today_str = today.isoformat()
    stats: dict[str, Any] = {}

    week_start = today - timedelta(days=today.weekday())
    week_body = _wash_waterpower_body(
        appliance_code, uid, category, project_no
    )
    week_body.update(
        {
            "startTime": week_start.isoformat(),
            "endTime": (week_start + timedelta(days=6)).isoformat(),
        }
    )
    response = await cloud.app_plugin_request(
        _WASH_WATERPOWER_API.format(period="Week"),
        week_body,
        sign_request=False,
    )
    result = _plugin_result(response, "errorCode")
    if isinstance(result, list) and result and isinstance(result[0], dict):
        week_item = result[0]
        for source, target in (
            ("weekPower", "weekly_energy_consumption"),
            ("weekWater", "weekly_water_consumption"),
        ):
            value = _to_float(week_item.get(source))
            if value is not None:
                stats[target] = value
        day_item = _find_item(week_item.get("dayList"), "day", today_str)
        if day_item:
            for source, target in (
                ("dayPower", "today_energy_consumption"),
                ("dayWater", "today_water_consumption"),
            ):
                value = _to_float(day_item.get(source))
                if value is not None:
                    stats[target] = value

    month_body = _wash_waterpower_body(
        appliance_code, uid, category, project_no
    )
    month_body["month"] = today.strftime("%Y-%m")
    response = await cloud.app_plugin_request(
        _WASH_WATERPOWER_API.format(period="Month"),
        month_body,
        sign_request=False,
    )
    result = _plugin_result(response, "errorCode")
    if isinstance(result, dict):
        for source, target in (
            ("monthPower", "monthly_energy_consumption"),
            ("monthWater", "monthly_water_consumption"),
        ):
            value = _to_float(result.get(source))
            if value is not None:
                stats[target] = value

    return stats

async def async_query_colmo_filter_score(cloud, appliance_code: int, sn: str) -> int | None:
    """Return the COLMO filter score only after Meiju monitoring is initialized."""
    device = {"deviceId": int(appliance_code), "deviceSn": sn}
    status = _plugin_result(await cloud.app_plugin_request(
        "/jykt/rac-air/filter/isExist", device
    ), "errCode")
    if not isinstance(status, dict) or status.get("isExist") not in (0, 1):
        raise ValueError("Missing filter monitoring status")
    if status["isExist"] == 0:
        return None
    result = _plugin_result(await cloud.app_plugin_request(
        "/jykt/rac-air/filter/queryPurifyValue", {**device, "newPurifyScope": 1}
    ), "errCode")
    if not isinstance(result, dict) or result.get("score") is None:
        raise ValueError("Missing filter cleanliness score")
    return max(0, min(100, int(result["score"])))

async def async_fetch_cloud_stats(
    cloud,
    *,
    device_type: int,
    appliance_code,
    sn8: str = "",
    category: str = "",
    project_no: str = "",
    model_number: int | str = 0,
    drum_locations: dict[str, int] | None = None,
) -> dict[str, Any]:
    """Fetch all cloud statistics supported for a device type."""
    if cloud is None:
        return {}

    today = date.today()
    if device_type == 0xB6:
        return await _fetch_range_hood(cloud, appliance_code, sn8)
    if device_type == 0xAC:
        return await _fetch_air_conditioner(cloud, appliance_code, today)
    if device_type == 0xD9:
        return await _fetch_compound_washer(
            cloud,
            appliance_code,
            today,
            drum_locations,
            str(project_no or model_number or ""),
        )
    if device_type == 0xDB:
        category = category or _WASH_DEFAULT_CATEGORY
        project_no = (
            project_no
            or await cloud.get_project_no(appliance_code)
            or _WASH_DEFAULT_PROJECT_NO
        )
        if project_no == _WASH_WATERPOWER_PROJECT_NO:
            return await _fetch_washing_machine_waterpower(
                cloud, appliance_code, today, category, project_no
            )
        return await _fetch_washing_machine(
            cloud, appliance_code, today, category, project_no
        )
    if device_type == 0xE1:
        return await _fetch_dishwasher(cloud, appliance_code, today)
    if device_type == 0xE3:
        return await _fetch_gas_water_heater(cloud, appliance_code)
    return {}
