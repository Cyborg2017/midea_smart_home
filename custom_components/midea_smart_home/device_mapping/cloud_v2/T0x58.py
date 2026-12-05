from custom_components.midea_smart_home.device_mapping._common import *

DEVICE_SPECIFIC_ENDPOINTS = {
    "dashboard": "/v1/fish-tank/feeding-records/dashboard",
    "filter_materials": "/v1/fish-tank/filter-materials/list"
}

DEVICE_MAPPING = {
    "default": {
        "rationale": ["off", "on"],
        "specific_endpoints": DEVICE_SPECIFIC_ENDPOINTS,
        "entities": {
            Platform.SENSOR: {
                "fishTank.currentWaterTemperature": {
                    "translation_key": "current_water_temperature",
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS
                },
                "today_feed_count": {
                    "translation_key": "today_feed_count",
                    "section": "dashboard",
                    "field": "todayFeedPortionCount",
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "filter_remaining_days_slot1": {
                    "translation_key": "filter_remaining_days_slot1",
                    "section": "filter_materials",
                    "field": "remainingDays",
                    "list_match": {"slot": 1},
                    "state_class": SensorStateClass.MEASUREMENT,
                    "unit_of_measurement": UnitOfTime.DAYS
                },
                "filter_remaining_percent_slot1": {
                    "translation_key": "filter_remaining_percent_slot1",
                    "section": "filter_materials",
                    "field": "remainingPercent",
                    "list_match": {"slot": 1},
                    "state_class": SensorStateClass.MEASUREMENT,
                    "unit_of_measurement": PERCENTAGE
                },
                "filter_remaining_days_slot2": {
                    "translation_key": "filter_remaining_days_slot2",
                    "section": "filter_materials",
                    "field": "remainingDays",
                    "list_match": {"slot": 2},
                    "state_class": SensorStateClass.MEASUREMENT,
                    "unit_of_measurement": UnitOfTime.DAYS
                },
                "filter_remaining_percent_slot2": {
                    "translation_key": "filter_remaining_percent_slot2",
                    "section": "filter_materials",
                    "field": "remainingPercent",
                    "list_match": {"slot": 2},
                    "state_class": SensorStateClass.MEASUREMENT,
                    "unit_of_measurement": PERCENTAGE
                },
                "filter_install_time_slot1": {
                    "translation_key": "filter_install_time_slot1",
                    "section": "filter_materials",
                    "field": "lastReplacementTime",
                    "list_match": {"slot": 1}
                },
                "filter_install_time_slot2": {
                    "translation_key": "filter_install_time_slot2",
                    "section": "filter_materials",
                    "field": "lastReplacementTime",
                    "list_match": {"slot": 2}
                }
            },
            Platform.BINARY_SENSOR: {
                "fishTank.waterTemperatureState": {
                    "translation_key": "water_temperature_state",
                    "device_class": BinarySensorDeviceClass.PROBLEM
                },
                "fishTank.waterPumpState": {
                    "translation_key": "water_pump_running",
                    "device_class": BinarySensorDeviceClass.PROBLEM
                },
                "fishTank.feedingProtectionStatus": {
                    "translation_key": "feeding_protection_status",
                    "device_class": BinarySensorDeviceClass.RUNNING
                }
            },
            Platform.SWITCH: {
                "fishTank.power": {
                    "translation_key": "power"
                },
                "fishTank.waterPumpSwitch": {
                    "translation_key": "water_pump_switch"
                },
                "fishTank.feedProtectionSwitch": {
                    "translation_key": "feed_protection_switch"
                },
                "fishTank.indicatorLightSwitch": {
                    "translation_key": "indicator_light_switch"
                },
                "fishTank.silentSwitch": {
                    "translation_key": "silent_switch"
                },
                "fishTank.waterPumpDisconnectAlertSwitch": {
                    "translation_key": "water_pump_disconnect_alert_switch"
                },
                "childLock.childLockSwitch": {
                    "translation_key": "child_lock_switch"
                }
            },
            Platform.NUMBER: {
                "petFeeder.feedCycle": {
                    "translation_key": "feed_cycle",
                    "unit_of_measurement": UnitOfTime.HOURS,
                    "min": 24,
                    "max": 72,
                    "step": 1
                },
                "fishTank.waterTemperatureRangeSet.minimumTemperature": {
                    "translation_key": "water_temperature_min",
                    "thing_key": "fishTank.waterTemperatureRangeSet",
                    "field": "minimumTemperature",
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "min": 0,
                    "max": 40,
                    "step": 1
                },
                "fishTank.waterTemperatureRangeSet.maximumTemperature": {
                    "translation_key": "water_temperature_max",
                    "thing_key": "fishTank.waterTemperatureRangeSet",
                    "field": "maximumTemperature",
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "min": 0,
                    "max": 40,
                    "step": 1
                }
            },
            Platform.TIME: {
                "fishTank.silentTimeConfig.startTime": {
                    "translation_key": "silent_start_time",
                    "thing_key": "fishTank.silentTimeConfig",
                    "field": "startTime",
                    "value_format": "minutes"
                },
                "fishTank.silentTimeConfig.endTime": {
                    "translation_key": "silent_end_time",
                    "thing_key": "fishTank.silentTimeConfig",
                    "field": "endTime",
                    "value_format": "minutes"
                }
            },
            Platform.SELECT: {
                "fishTank.waterPumpDisconnectDelayTime": {
                    "translation_key": "water_pump_disconnect_delay_time",
                    "options": [10, 30, 60, 300],
                    "options_translation_keys": [
                        "delay_10s",
                        "delay_30s",
                        "delay_1min",
                        "delay_5min"
                    ]
                },
                "fishTank.waterPumpPauseTime": {
                    "translation_key": "water_pump_pause_time",
                    "options": [180, 300, 600, 900],
                    "options_translation_keys": [
                        "pause_3min",
                        "pause_5min",
                        "pause_10min",
                        "pause_15min"
                    ]
                }
            },
            Platform.LIGHT: {
                "fish_light": {
                    "power_key": "light.power",
                    "brightness_key": "light.brightness",
                    "effect_key": "light.currentExecutionSence",
                    "scenes": [0, 1, 2, 3, 4, 5],
                    "scenes_translation_keys": [
                        "light_scene_0",
                        "light_scene_1",
                        "light_scene_2",
                        "light_scene_3",
                        "light_scene_4",
                        "light_scene_5"
                    ]
                }
            },
            Platform.BUTTON: {
                "petFeeder.manualFeed": {
                    "translation_key": "manual_feed",
                    "module_code": "petFeeder",
                    "action_code": "manualFeed",
                    "body": {"feedPortion": 1}
                }
            }
        }
    }
}
