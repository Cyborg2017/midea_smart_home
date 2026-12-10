from custom_components.midea_smart_home.device_mapping._common import *

DEVICE_MAPPING = {
    "default": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.FAN: {
                "fan": {
                    "translation_key": "air_purifier",
                    "power": "power",
                    "speeds": list({"wind_speed": value + 1} for value in range(0, 3)),
                    "preset_modes": {
                        "auto": {
                            "mode": "auto"
                        },
                        "air_dry": {
                            "mode": "air_dry"
                        },
                        "fast": {
                            "mode": "fast"
                        },
                        "manual": {
                            "mode": "manual",
                            "speeds": list({"wind_speed": value + 1} for value in range(0, 3))
                        },
                        "sleep": {
                            "mode": "sleep"
                        }
                    }
                }
            },
            Platform.LOCK: {
                "lock": {
                    "translation_key": "child_lock"
                }
            },
            Platform.NUMBER: {
                "hosting_upper": {
                    "min": 10,
                    "max": 75,
                    "step": 1,
                    "mode": "box",
                    "mode": "box"
                },
                "hosting_lower": {
                    "min": 10,
                    "max": 75,
                    "step": 1,
                    "mode": "box",
                    "mode": "box"
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "buzzer": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "waterions":{
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "hosting": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.SELECT: {
                "bias_gear":{
                    "options": {
                        "none": {"bias_gear": 4},
                        "conversation_scene": {"bias_gear": -10},
                        "yoga_scene": {"bias_gear": -20}
                    },
                    "command": {
                        "mode": "auto",
                        "sub_mode": "denoise"
                    }
                },
                "bright": {
                    "options": {
                        "full": {"bright": 0},
                        "half": {"bright": 6},
                        "off": {"bright": 7}
                    }
                }
            },
            Platform.SENSOR: {
                "deep_filter_percent": {
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "temperature_feedback": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "cur_temperature"
                },
                "humidify_feedback": {
                    "device_class": SensorDeviceClass.HUMIDITY,
                    "unit_of_measurement": "%",
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "cur_humidity"
                },
                "hcho":{
                    "device_class": SensorDeviceClass.VOLATILE_ORGANIC_COMPOUNDS,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT,
                },
                "pm1":{
                    "device_class": SensorDeviceClass.PM1,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT,
                },
                "pm25":{
                    "device_class": SensorDeviceClass.PM25,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "pm10":{
                    "device_class": SensorDeviceClass.PM10,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT,
                },
                "purifying_rate":{
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "tvoc":{
                    "device_class": SensorDeviceClass.VOLATILE_ORGANIC_COMPOUNDS,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "tvoc_density"
                }
            }
        }
    },
    "default_air_purifier": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.FAN: {
                "fan": {
                    "translation_key": "air_purifier",
                    "power": "power",
                    "speeds": list({"wind_speed": value + 1} for value in range(0, 3)),
                    "preset_modes": {
                        "auto": {
                            "mode": "auto",
                        },
                        "air_dry": {
                            "mode": "air_dry"
                        },
                        "fast": {
                            "mode": "fast"
                        },
                        "manual": {
                            "mode": "manual",
                            "speeds": list({"wind_speed": value + 1} for value in range(0, 3))
                        },
                        "sleep": {
                            "mode": "sleep"
                        }
                    }
                }
            },
            Platform.LOCK: {
                "lock": {
                    "translation_key": "child_lock"
                }
            },
            Platform.NUMBER: {
                "hosting_upper": {
                    "min": 10,
                    "max": 75,
                    "step": 1,
                    "mode": "box"
                },
                "hosting_lower": {
                    "min": 10,
                    "max": 75,
                    "step": 1,
                    "mode": "box"
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "buzzer": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "waterions":{
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "hosting": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.SELECT: {
                "bias_gear":{
                    "options": {
                        "none": {"bias_gear": 4},
                        "conversation_scene": {"bias_gear": -10},
                        "yoga_scene": {"bias_gear": -20}
                    },
                    "command": {
                        "mode": "auto",
                        "sub_mode": "denoise"
                    }
                },
                "bright": {
                    "options": {
                        "full": {"bright": 0},
                        "half": {"bright": 6},
                        "off": {"bright": 7}
                    }
                }
            },
            Platform.SENSOR: {
                "deep_filter_percent": {
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "temperature_feedback": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "cur_temperature"
                },
                "humidify_feedback": {
                    "device_class": SensorDeviceClass.HUMIDITY,
                    "unit_of_measurement": "%",
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "cur_humidity"
                },
                "hcho":{
                    "device_class": SensorDeviceClass.VOLATILE_ORGANIC_COMPOUNDS,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT,
                },
                "pm1":{
                    "device_class": SensorDeviceClass.PM1,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT,
                },
                "pm25":{
                    "device_class": SensorDeviceClass.PM25,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "pm10":{
                    "device_class": SensorDeviceClass.PM10,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                },
                "purifying_rate":{
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "tvoc":{
                    "device_class": SensorDeviceClass.VOLATILE_ORGANIC_COMPOUNDS,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "tvoc_density"
                }
            }
        }
    },
    "571Z3081": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.FAN: {
                "fan": {
                    "translation_key": "air_purifier",
                    "power": "power",
                    "speeds": list({"wind_speed": value + 1} for value in range(0, 3)),
                    "preset_modes": {
                        "auto": {
                            "mode": "auto"
                        },
                        "air_dry": {
                            "mode": "air_dry"
                        },
                        "manual": {
                            "mode": "manual",
                            "speeds": list({"wind_speed": value + 1} for value in range(0, 3))
                        },
                        "sleep": {
                            "mode": "sleep"
                        }
                    }
                }
            },
            Platform.LOCK: {
                "lock": {
                    "translation_key": "child_lock"
                }
            },
            Platform.NUMBER: {
                "hosting_upper": {
                    "min": 10,
                    "max": 75,
                    "step": 1,
                    "mode": "box"
                },
                "hosting_lower": {
                    "min": 10,
                    "max": 75,
                    "step": 1,
                    "mode": "box"
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "buzzer": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "waterions":{
                    "device_class": SwitchDeviceClass.SWITCH,
                }
            },
            Platform.SELECT: {
                "bias_gear":{
                    "options": {
                        "none": {"bias_gear": 4},
                        "conversation_scene": {"bias_gear": -10},
                        "yoga_scene": {"bias_gear": -20}
                    },
                    "command": {
                        "mode": "auto",
                        "sub_mode": "denoise"
                    }
                },
                "bright": {
                    "options": {
                        "full": {"bright": 0},
                        "half": {"bright": 6},
                        "off": {"bright": 7}
                    }
                }
            },
            Platform.SENSOR: {
                "deep_filter_percent": {
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "temperature_feedback": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "cur_temperature"
                },
                "humidify_feedback": {
                    "device_class": SensorDeviceClass.HUMIDITY,
                    "unit_of_measurement": "%",
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "cur_humidity"
                },
                "hcho":{
                    "device_class": SensorDeviceClass.VOLATILE_ORGANIC_COMPOUNDS,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT,
                },
                "pm1":{
                    "device_class": SensorDeviceClass.PM1,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT,
                },
                "pm25":{
                    "device_class": SensorDeviceClass.PM25,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "pm10":{
                    "device_class": SensorDeviceClass.PM10,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT,
                }
            }
        }
    },
    "571Z306N": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.FAN: {
                "fan": {
                    "translation_key": "air_purifier",
                    "power": "power",
                    "speeds": list({"wind_speed": value + 1} for value in range(0, 99)),
                    "preset_modes": {
                        "sleep": {
                            "mode": "sleep"
                        },
                        "fast": {
                            "mode": "fast"
                        },
                        "auto": {
                            "mode": "auto",
                            "hosting": "on"
                        },
                        "manual": {
                            "mode": "manual",
                            "speeds": list({"wind_speed": value + 1} for value in range(0, 12))
                        }
                    }
                }
            },
            Platform.LOCK: {
                "lock": {
                    "translation_key": "child_lock"
                }
            },
            Platform.NUMBER: {
                "hosting_upper": {
                    "min": 10,
                    "max": 75,
                    "step": 1,
                    "mode": "box"
                },
                "hosting_lower": {
                    "min": 10,
                    "max": 75,
                    "step": 1,
                    "mode": "box"
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "buzzer": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "waterions":{
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "anion"
                }
            },
            Platform.SELECT: {
                "bright": {
                    "options": {
                        "full": {"bright": 0},
                        "half": {"bright": 6},
                        "off": {"bright": 7}
                    }
                }
            },
            Platform.SENSOR: {
                "deep_filter_percent": {
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "pm25":{
                    "device_class": SensorDeviceClass.PM25,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "purifying_rate":{
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "tvoc":{
                    "device_class": SensorDeviceClass.VOLATILE_ORGANIC_COMPOUNDS,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "tvoc_density"
                }
            }
        }
    },
    "571Z308Q": {
        "rationale": ["off", "on"],
        "calculate": {
            "get": [
                {
                    "lvalue": "[hcho_value]",
                    "rvalue": "0 if [hcho] == 65535 else [hcho]"
                },
                {
                    "lvalue": "[pm25_value]",
                    "rvalue": "0 if [pm25] == 65535 else [pm25]"
                },
                {
                    "lvalue": "[pm10_value]",
                    "rvalue": "0 if [pm10] == 65535 else [pm10]"
                },
            ]
        },
        "entities": {
            Platform.FAN: {
                "fan": {
                    "translation_key": "air_purifier",
                    "power": "power",
                    "speeds": list({"wind_speed": value + 1} for value in range(0, 3)),
                    "preset_modes": {
                        "auto": {
                            "mode": "auto"
                        },
                        "manual": {
                            "mode": "manual",
                            "speeds": list({"wind_speed": value + 1} for value in range(0, 3))
                        },
                        "sleep": {
                            "mode": "sleep"
                        }
                    }
                }
            },
            Platform.LOCK: {
                "lock": {
                    "translation_key": "child_lock"
                }
            },
            Platform.NUMBER: {
                "hosting_upper": {
                    "min": 10,
                    "max": 75,
                    "step": 1,
                    "mode": "box"
                },
                "hosting_lower": {
                    "min": 10,
                    "max": 75,
                    "step": 1,
                    "mode": "box"
                },
                "hosting_hcho_upper": {
                    "min": 20,
                    "max": 80,
                    "step": 1,
                    "mode": "box"
                },
                "hosting_hcho_lower": {
                    "min": 20,
                    "max": 80,
                    "step": 1,
                    "mode": "box"
                },
                "hosting_voc_upper": {
                    "min": 60,
                    "max": 150,
                    "step": 1,
                    "mode": "box"
                },
                "hosting_voc_lower": {
                    "min": 10,
                    "max": 55,
                    "step": 1,
                    "mode": "box"
                },
                "hosting_pm10_upper": {
                    "min": 150,
                    "max": 250,
                    "step": 1,
                    "mode": "box"
                },
                "hosting_pm10_lower": {
                    "min": 20,
                    "max": 145,
                    "step": 1,
                    "mode": "box"
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "buzzer": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "waterions":{
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "hosting": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "light1_diy_enable": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "light2_diy_enable": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.SELECT: {
                "bright": {
                    "options": {
                        "full": {"bright": 0},
                        "off": {"bright": 7}
                    }
                },
                "hosting_fan_open": {
                    "options": {
                        "all": {"hosting_fan_open": "all"},
                        "up": {"hosting_fan_open": "up"},
                        "down": {"hosting_fan_open": "down"}
                    }
                },
                "light_bright": {
                    "options": {
                        "on": {
                            "light_bright": 100,
                            "light1_diy_enable": "off",
                            "light2_diy_enable": "off"
                        },
                        "off": {
                            "light_bright": 0,
                            "light1_diy_enable": "off",
                            "light2_diy_enable": "off"
                        },
                        "diy": {
                            "light_bright": 100,
                            "light1_diy_enable": "on",
                            "light2_diy_enable": "on"
                        }
                    }
                },
                "light1_color": {
                    "options": {
                        "blue": {"light1_color": 1},
                        "green": {"light1_color": 2},
                        "orange": {"light1_color": 3},
                        "red": {"light1_color": 4},
                        "white": {"light1_color": 5},
                        "light_blue": {"light1_color": 6},
                        "light_green": {"light1_color": 7},
                        "yellow": {"light1_color": 8},
                        "pink": {"light1_color": 9},
                        "purple": {"light1_color": 10}
                    }
                },
                "light2_color": {
                    "options": {
                        "blue": {"light2_color": 1},
                        "green": {"light2_color": 2},
                        "orange": {"light2_color": 3},
                        "red": {"light2_color": 4},
                        "white": {"light2_color": 5},
                        "light_blue": {"light2_color": 6},
                        "light_green": {"light2_color": 7},
                        "yellow": {"light2_color": 8},
                        "pink": {"light2_color": 9},
                        "purple": {"light2_color": 10}
                    }
                }
            },
            Platform.SENSOR: {
                "deep_filter_percent": {
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "temperature_feedback": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "cur_temperature"
                },
                "humidify_feedback": {
                    "device_class": SensorDeviceClass.HUMIDITY,
                    "unit_of_measurement": "%",
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "cur_humidity"
                },
                "hcho_value": {
                    "device_class": SensorDeviceClass.VOLATILE_ORGANIC_COMPOUNDS,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "hcho"
                },
                "pm1": {
                    "device_class": SensorDeviceClass.PM1,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "pm25_value": {
                    "device_class": SensorDeviceClass.PM25,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "pm25"
                },
                "pm10_value": {
                    "device_class": SensorDeviceClass.PM10,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "pm10"
                },
                "purifying_rate": {
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "tvoc": {
                    "device_class": SensorDeviceClass.VOLATILE_ORGANIC_COMPOUNDS,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "tvoc_density"
                },
                "voc_value": {
                    "device_class": SensorDeviceClass.VOLATILE_ORGANIC_COMPOUNDS,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "voc_density"
                },
                "ash_tvoc": {
                    "device_class": SensorDeviceClass.VOLATILE_ORGANIC_COMPOUNDS,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "smell_tvoc": {
                    "device_class": SensorDeviceClass.VOLATILE_ORGANIC_COMPOUNDS,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    }
}
