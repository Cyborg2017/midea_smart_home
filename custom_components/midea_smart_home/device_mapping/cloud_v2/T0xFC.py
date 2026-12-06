from custom_components.midea_smart_home.device_mapping._common import *

DEVICE_MAPPING = {
    "default": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.SWITCH: {
                "power": {
                    "thing_key": "airPurifier.power",
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "waterions": {
                    "thing_key": "airPurifier.netIonsSwitch",
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "buzzer": {
                    "thing_key": "promptTone.promptToneSwitch",
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.LOCK: {
                "child_lock": {
                    "thing_key": "childLock.childLockSwitch"
                }
            },
            Platform.NUMBER: {
                "hosting_upper": {
                    "thing_key": "airPurifier.intelligentHostingPowerOnPm2_5",
                    "min": 10,
                    "max": 75,
                    "step": 1,
                    "mode": "box"
                },
                "hosting_lower": {
                    "thing_key": "airPurifier.intelligentHostingPowerOffPm2_5",
                    "min": 10,
                    "max": 75,
                    "step": 1,
                    "mode": "box"
                }
            },
            Platform.SELECT: {
                "purifier_wind_speed": {
                    "thing_key": "airPurifier.windSpeed",
                    "options": [1, 2, 3],
                    "options_translation_keys": ["low", "middle", "high"]
                },
                "purifier_work_mode": {
                    "thing_key": "airPurifier.workMode",
                    "options": [0, 2, 5, 6],
                    "options_translation_keys": [
                        "manual",
                        "sleep",
                        "hosting",
                        "air_dry"
                    ]
                },
                "bright": {
                    "thing_key": "screenDisplay.brightnessGear",
                    "options": [0, 1, 2],
                    "options_translation_keys": ["off", "half", "full"]
                },
                "noise_mode": {
                    "translation_key": "bias_gear",
                    "options_translation_keys": [
                        "none",
                        "conversation_scene",
                        "yoga_scene"
                    ],
                    "options": {
                        "none": {
                            "airPurifier.autoModeSelection": 0
                        },
                        "conversation_scene": {
                            "airPurifier.autoModeSelection": 3,
                            "airPurifier.autoModeWindSpeedOffsetValue": -10
                        },
                        "yoga_scene": {
                            "airPurifier.autoModeSelection": 3,
                            "airPurifier.autoModeWindSpeedOffsetValue": -20
                        }
                    }
                }
            },
            Platform.SENSOR: {
                "pm25": {
                    "thing_key": "airPurifier.pm2_5",
                    "device_class": SensorDeviceClass.PM25,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER
                },
                "pm10": {
                    "thing_key": "airPurifier.pm10",
                    "device_class": SensorDeviceClass.PM10,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER
                },
                "hcho": {
                    "thing_key": "airPurifier.formaldehyde",
                    "state_class": SensorStateClass.MEASUREMENT,
                    "unit_of_measurement": "mg/m³"
                },
                "cur_temperature": {
                    "thing_key": "airPurifier.currentTemperature",
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS
                },
                "cur_humidity": {
                    "thing_key": "airPurifier.currentHumidity",
                    "device_class": SensorDeviceClass.HUMIDITY,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "unit_of_measurement": PERCENTAGE
                },
                "deep_filter_percent": {
                    "thing_key": "compositeAirFilter.filterLeftLife",
                    "state_class": SensorStateClass.MEASUREMENT,
                    "unit_of_measurement": PERCENTAGE
                }
            }
        }
    }
}
