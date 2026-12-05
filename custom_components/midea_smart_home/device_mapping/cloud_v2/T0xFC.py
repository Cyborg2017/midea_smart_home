from custom_components.midea_smart_home.device_mapping._common import *

DEVICE_MAPPING = {
    "default": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.SWITCH: {
                "airPurifier.power": {
                    "translation_key": "power",
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "airPurifier.netIonsSwitch": {
                    "translation_key": "waterions",
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "promptTone.promptToneSwitch": {
                    "translation_key": "buzzer",
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.LOCK: {
                "childLock.childLockSwitch": {
                    "translation_key": "child_lock"
                }
            },
            Platform.NUMBER: {
                "airPurifier.intelligentHostingPowerOnPm2_5": {
                    "translation_key": "hosting_upper",
                    "min": 10,
                    "max": 75,
                    "step": 1,
                    "mode": "box"
                },
                "airPurifier.intelligentHostingPowerOffPm2_5": {
                    "translation_key": "hosting_lower",
                    "min": 10,
                    "max": 75,
                    "step": 1,
                    "mode": "box"
                }
            },
            Platform.SELECT: {
                "airPurifier.windSpeed": {
                    "translation_key": "purifier_wind_speed",
                    "options": [1, 2, 3],
                    "options_translation_keys": ["low", "middle", "high"]
                },
                "airPurifier.workMode": {
                    "translation_key": "purifier_work_mode",
                    "options": [0, 2, 5, 6],
                    "options_translation_keys": [
                        "manual",
                        "sleep",
                        "hosting",
                        "air_dry"
                    ]
                },
                "screenDisplay.brightnessGear": {
                    "translation_key": "bright",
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
                "airPurifier.pm2_5": {
                    "translation_key": "pm25",
                    "device_class": SensorDeviceClass.PM25,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER
                },
                "airPurifier.pm10": {
                    "translation_key": "pm10",
                    "device_class": SensorDeviceClass.PM10,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER
                },
                "airPurifier.formaldehyde": {
                    "translation_key": "hcho",
                    "state_class": SensorStateClass.MEASUREMENT,
                    "unit_of_measurement": "mg/m³"
                },
                "airPurifier.currentTemperature": {
                    "translation_key": "cur_temperature",
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS
                },
                "airPurifier.currentHumidity": {
                    "translation_key": "cur_humidity",
                    "device_class": SensorDeviceClass.HUMIDITY,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "unit_of_measurement": PERCENTAGE
                },
                "compositeAirFilter.filterLeftLife": {
                    "translation_key": "deep_filter_percent",
                    "state_class": SensorStateClass.MEASUREMENT,
                    "unit_of_measurement": PERCENTAGE
                }
            }
        }
    }
}
