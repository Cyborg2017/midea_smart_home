from custom_components.midea_smart_home.device_mapping._common import *

DEVICE_MAPPING = {
    "default": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.CLIMATE: {
                "bath_heater": {
                    "power": "mode",
                    "hvac_modes": {
                        "off": {"mode": "close_all"}
                    },
                    "preset_modes": {
                        "close": {"mode": "close_all"},
                        "heating": {"mode": "heating"},
                        "bath": {"mode": "bath"},
                        "ventilation": {"mode": "ventilation"},
                        "drying": {"mode": "drying"},
                        "blowing": {"mode": "blowing"}
                    },
                    "target_temperature": {
                        "heating": "heating_temperature",
                        "bath": "bath_temperature"
                    },
                    "current_temperature": "current_temperature",
                    "fan_modes": {
                        "ventilation": {
                            "key": "ventilation_speed",
                            "options": {
                                "silent": {"ventilation_speed": "15"},
                                "soft_wind": {"ventilation_speed": "48"},
                                "standard": {"ventilation_speed": "70"},
                                "strong": {"ventilation_speed": "82"},
                                "storm": {"ventilation_speed": "93"}
                            }
                        },
                        "blowing": {
                            "key": "blowing_speed",
                            "options": {
                                "silent": {"blowing_speed": "42"},
                                "soft_wind": {"blowing_speed": "53"},
                                "standard": {"blowing_speed": "70"},
                                "strong": {"blowing_speed": "81"},
                                "storm": {"blowing_speed": "88"}
                            }
                        }
                    },
                    "swing_modes": {
                        "heating": {
                            "key": "heating_direction",
                            "options": {
                                "60": {"heating_direction": "60"},
                                "70": {"heating_direction": "70"},
                                "80": {"heating_direction": "80"},
                                "90": {"heating_direction": "90"},
                                "100": {"heating_direction": "100"},
                                "110": {"heating_direction": "110"},
                                "120": {"heating_direction": "120"},
                                "swing": {"heating_direction": "253"}
                            }
                        },
                        "bath": {
                            "key": "bath_direction",
                            "options": {
                                "60": {"bath_direction": "60"},
                                "70": {"bath_direction": "70"},
                                "80": {"bath_direction": "80"},
                                "90": {"bath_direction": "90"},
                                "100": {"bath_direction": "100"},
                                "110": {"bath_direction": "110"},
                                "120": {"bath_direction": "120"},
                                "swing": {"bath_direction": "253"}
                            }
                        },
                        "blowing": {
                            "key": "blowing_direction",
                            "options": {
                                "60": {"blowing_direction": "60"},
                                "70": {"blowing_direction": "70"},
                                "80": {"blowing_direction": "80"},
                                "90": {"blowing_direction": "90"},
                                "100": {"blowing_direction": "100"},
                                "110": {"blowing_direction": "110"},
                                "120": {"blowing_direction": "120"},
                                "swing": {"blowing_direction": "253"}
                            }
                        },
                        "drying": {
                            "key": "drying_direction",
                            "options": {
                                "60": {"drying_direction": "60"},
                                "70": {"drying_direction": "70"},
                                "80": {"drying_direction": "80"},
                                "90": {"drying_direction": "90"},
                                "100": {"drying_direction": "100"},
                                "110": {"drying_direction": "110"},
                                "120": {"drying_direction": "120"},
                                "swing": {"drying_direction": "253"}
                            }
                        }
                    },
                    "min_temp": 30,
                    "max_temp": 42,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                }
            },
            Platform.LIGHT: {
                "main_light": {
                    "power": "light_mode",
                    "brightness": {"main_light_brightness": [10, 100]},
                    "rationale": ["close_all", "main_light"]
                },
                "night_light": {
                    "power": "light_mode",
                    "brightness": {"night_light_brightness": [5, 30]},
                    "rationale": ["close_all", "night_light"]
                }
            },
            Platform.NUMBER: {
                "radar_induction_closing_time": {
                    "min": 1,
                    "max": 5,
                    "step": 1,
                    "mode": "box",
                    "unit_of_measurement": UnitOfTime.MINUTES
                }
            },
            Platform.SWITCH: {
                "radar_induction_enable": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "wifi_led_enable": {
                    "device_class": SwitchDeviceClass.SWITCH,
                }
            },
            Platform.BINARY_SENSOR: {
                "current_radar_status": {
                    "device_class": BinarySensorDeviceClass.OCCUPANCY
                }
            },
            Platform.SENSOR: {
                "night_light_brightness": {
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "main_light_brightness": {
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "current_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "cur_temperature"
                }
            }
        }
    },
    "default_bath_heater": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.CLIMATE: {
                "bath_heater": {
                    "power": "mode",
                    "hvac_modes": {
                        "off": {"mode": "close_all"}
                    },
                    "preset_modes": {
                        "close": {"mode": "close_all"},
                        "heating": {"mode": "heating"},
                        "bath": {"mode": "bath"},
                        "ventilation": {"mode": "ventilation"},
                        "drying": {"mode": "drying"},
                        "blowing": {"mode": "blowing"}
                    },
                    "target_temperature": {
                        "heating": "heating_temperature",
                        "bath": "bath_temperature"
                    },
                    "current_temperature": "current_temperature",
                    "fan_modes": {
                        "ventilation": {
                            "key": "ventilation_speed",
                            "options": {
                                "silent": {"ventilation_speed": "15"},
                                "soft_wind": {"ventilation_speed": "48"},
                                "standard": {"ventilation_speed": "70"},
                                "strong": {"ventilation_speed": "82"},
                                "storm": {"ventilation_speed": "93"}
                            }
                        },
                        "blowing": {
                            "key": "blowing_speed",
                            "options": {
                                "silent": {"blowing_speed": "42"},
                                "soft_wind": {"blowing_speed": "53"},
                                "standard": {"blowing_speed": "70"},
                                "strong": {"blowing_speed": "81"},
                                "storm": {"blowing_speed": "88"}
                            }
                        }
                    },
                    "swing_modes": {
                        "heating": {
                            "key": "heating_direction",
                            "options": {
                                "60": {"heating_direction": "60"},
                                "70": {"heating_direction": "70"},
                                "80": {"heating_direction": "80"},
                                "90": {"heating_direction": "90"},
                                "100": {"heating_direction": "100"},
                                "110": {"heating_direction": "110"},
                                "120": {"heating_direction": "120"},
                                "swing": {"heating_direction": "253"}
                            }
                        },
                        "bath": {
                            "key": "bath_direction",
                            "options": {
                                "60": {"bath_direction": "60"},
                                "70": {"bath_direction": "70"},
                                "80": {"bath_direction": "80"},
                                "90": {"bath_direction": "90"},
                                "100": {"bath_direction": "100"},
                                "110": {"bath_direction": "110"},
                                "120": {"bath_direction": "120"},
                                "swing": {"bath_direction": "253"}
                            }
                        },
                        "blowing": {
                            "key": "blowing_direction",
                            "options": {
                                "60": {"blowing_direction": "60"},
                                "70": {"blowing_direction": "70"},
                                "80": {"blowing_direction": "80"},
                                "90": {"blowing_direction": "90"},
                                "100": {"blowing_direction": "100"},
                                "110": {"blowing_direction": "110"},
                                "120": {"blowing_direction": "120"},
                                "swing": {"blowing_direction": "253"}
                            }
                        },
                        "drying": {
                            "key": "drying_direction",
                            "options": {
                                "60": {"drying_direction": "60"},
                                "70": {"drying_direction": "70"},
                                "80": {"drying_direction": "80"},
                                "90": {"drying_direction": "90"},
                                "100": {"drying_direction": "100"},
                                "110": {"drying_direction": "110"},
                                "120": {"drying_direction": "120"},
                                "swing": {"drying_direction": "253"}
                            }
                        }
                    },
                    "min_temp": 30,
                    "max_temp": 42,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                }
            },
            Platform.LIGHT: {
                "main_light": {
                    "power": "light_mode",
                    "brightness": {"main_light_brightness": [10, 100]},
                    "rationale": ["close_all", "main_light"]
                },
                "night_light": {
                    "power": "light_mode",
                    "brightness": {"night_light_brightness": [5, 30]},
                    "rationale": ["close_all", "night_light"]
                }
            },
            Platform.NUMBER: {
                "radar_induction_closing_time": {
                    "min": 1,
                    "max": 5,
                    "step": 1,
                    "mode": "box",
                    "unit_of_measurement": UnitOfTime.MINUTES
                }
            },
            Platform.SWITCH: {
                "radar_induction_enable": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "wifi_led_enable": {
                    "device_class": SwitchDeviceClass.SWITCH,
                }
            },
            Platform.BINARY_SENSOR: {
                "current_radar_status": {
                    "device_class": BinarySensorDeviceClass.OCCUPANCY
                }
            },
            Platform.SENSOR: {
                "night_light_brightness": {
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "main_light_brightness": {
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "current_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "cur_temperature"
                }
            }
        }
    },
    "57066708": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.CLIMATE: {
                "bath_heater": {
                    "power": "mode",
                    "hvac_modes": {
                        "off": {"mode": "close_all"}
                    },
                    "preset_modes": {
                        "close": {"mode": "close_all"},
                        "heating": {"mode": "heating"},
                        "soft_wind": {"mode": "soft_wind"},
                        "ventilation": {"mode": "ventilation"},
                        "blowing": {"mode": "blowing"}
                    },
                    "target_temperature": {
                        "heating": "heating_temperature",
                        "soft_wind": "soft_wind_temperature"
                    },
                    "current_temperature": "current_temperature",
                    "fan_modes": {
                        "ventilation": {
                            "key": "ventilation_speed",
                            "options": {
                                "silent": {"ventilation_speed": "20"},
                                "soft_wind": {"ventilation_speed": "40"},
                                "standard": {"ventilation_speed": "60"},
                                "strong": {"ventilation_speed": "80"},
                                "storm": {"ventilation_speed": "100"}
                            }
                        },
                        "blowing": {
                            "key": "blowing_speed",
                            "options": {
                                "silent": {"blowing_speed": "20"},
                                "soft_wind": {"blowing_speed": "40"},
                                "standard": {"blowing_speed": "60"},
                                "strong": {"blowing_speed": "80"},
                                "storm": {"blowing_speed": "100"}
                            }
                        }
                    },
                    "swing_modes": {
                        "heating": {
                            "key": "heating_direction",
                            "options": {
                                "60": {"heating_direction": "60"},
                                "70": {"heating_direction": "70"},
                                "80": {"heating_direction": "80"},
                                "90": {"heating_direction": "90"},
                                "100": {"heating_direction": "100"},
                                "110": {"heating_direction": "110"},
                                "120": {"heating_direction": "120"},
                                "swing": {"heating_direction": "253"}
                            }
                        },
                        "soft_wind": {
                            "key": "soft_wind_direction",
                            "options": {
                                "60": {"soft_wind_direction": "60"},
                                "70": {"soft_wind_direction": "70"},
                                "80": {"soft_wind_direction": "80"},
                                "90": {"soft_wind_direction": "90"},
                                "100": {"soft_wind_direction": "100"},
                                "110": {"soft_wind_direction": "110"},
                                "120": {"soft_wind_direction": "120"},
                                "swing": {"soft_wind_direction": "253"}
                            }
                        },
                        "blowing": {
                            "key": "blowing_direction",
                            "options": {
                                "60": {"blowing_direction": "60"},
                                "70": {"blowing_direction": "70"},
                                "80": {"blowing_direction": "80"},
                                "90": {"blowing_direction": "90"},
                                "100": {"blowing_direction": "100"},
                                "110": {"blowing_direction": "110"},
                                "120": {"blowing_direction": "120"},
                                "swing": {"blowing_direction": "253"}
                            }
                        }
                    },
                    "min_temp": 30,
                    "max_temp": 42,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                }
            },
            Platform.LIGHT: {
                "main_light": {
                    "power": "light_mode",
                    "brightness": {"main_light_brightness": [10, 100]},
                    "rationale": ["close_all", "main_light"]
                },
                "night_light": {
                    "power": "light_mode",
                    "brightness": {"night_light_brightness": [5, 30]},
                    "rationale": ["close_all", "night_light"]
                }
            },
            Platform.SWITCH: {
                "smelly_enable": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.BINARY_SENSOR: {
                "smelly_trigger": {
                    "device_class": BinarySensorDeviceClass.OCCUPANCY
                }
            },
            Platform.SENSOR: {
                "main_light_brightness": {
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "current_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "cur_temperature"
                },
                "smelly_level": {
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    "5706671E": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.CLIMATE: {
                "cooling_fan": {
                    "power": "mode",
                    "hvac_modes": {
                        "off": { "mode": "close_all" }
                    },
                    "preset_modes": {
                        "close": { "mode": "close_all" },
                        "ventilation": { "mode": "ventilation" },
                        "blowing": { "mode": "blowing"}
                    },
                    "fan_modes": {
                        "blowing": {
                            "key": "blowing_speed",
                            "options": {
                                "soft_wind": {"blowing_speed": "30"},
                                "strong": {"blowing_speed": "100"}
                            }
                        }
                    },
                    "swing_modes": {
                        "blowing": {
                            "key": "blowing_direction",
                            "options": {
                                "60": {"blowing_direction": "60"},
                                "70": {"blowing_direction": "70"},
                                "80": {"blowing_direction": "80"},
                                "90": {"blowing_direction": "90"},
                                "100": {"blowing_direction": "100"},
                                "110": {"blowing_direction": "110"},
                                "120": {"blowing_direction": "120"},
                                "swing": {"blowing_direction": "253"}
                            }
                        }
                    }
                }
            },
            Platform.LIGHT: {
                "main_light": {
                    "power": "light_mode",
                    "brightness": {"main_light_brightness": [10, 100]},
                    "rationale": ["close_all", "main_light"]
                }
            },
            Platform.SWITCH: {
                "smelly_enable": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.BINARY_SENSOR: {
                "smelly_trigger": {
                    "device_class": BinarySensorDeviceClass.OCCUPANCY
                }
            },
            Platform.SENSOR: {
                "current_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "cur_temperature"
                },
                "smelly_level": {
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "smelly_threshold": {
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    "M0100040": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.CLIMATE: {
                "bath_heater": {
                    "translation_key": "bath_heater",
                    "power": "mode",
                    "hvac_modes": {
                        "off": {"mode": "close_all"}
                    },
                    "preset_modes": {
                        "close": {"mode": "close_all"},
                        "heating": {"mode": "heating"},
                        "bath": {"mode": "bath"},
                        "ventilation": {"mode": "ventilation"},
                        "drying": {"mode": "drying"},
                        "blowing": {"mode": "blowing"},
                        "ventilation_blowing": {"mode": "ventilation,blowing"},
                        "ventilation_heating": {"mode": "ventilation,heating"}
                    },
                    "target_temperature": {
                        "heating": "heating_temperature",
                        "bath": "bath_temperature"
                    },
                    "current_temperature": "current_temperature",
                    "swing_modes": {
                        "heating": {
                            "key": "heating_direction",
                            "options": {
                                "60": {"heating_direction": "60"},
                                "70": {"heating_direction": "70"},
                                "80": {"heating_direction": "80"},
                                "90": {"heating_direction": "90"},
                                "100": {"heating_direction": "100"},
                                "110": {"heating_direction": "110"},
                                "120": {"heating_direction": "120"},
                                "swing": {"heating_direction": "253"}
                            }
                        },
                        "bath": {
                            "key": "bath_direction",
                            "options": {
                                "60": {"bath_direction": "60"},
                                "70": {"bath_direction": "70"},
                                "80": {"bath_direction": "80"},
                                "90": {"bath_direction": "90"},
                                "100": {"bath_direction": "100"},
                                "110": {"bath_direction": "110"},
                                "120": {"bath_direction": "120"},
                                "swing": {"bath_direction": "253"}
                            }
                        },
                        "blowing": {
                            "key": "blowing_direction",
                            "options": {
                                "60": {"blowing_direction": "60"},
                                "70": {"blowing_direction": "70"},
                                "80": {"blowing_direction": "80"},
                                "90": {"blowing_direction": "90"},
                                "100": {"blowing_direction": "100"},
                                "110": {"blowing_direction": "110"},
                                "120": {"blowing_direction": "120"},
                                "swing": {"blowing_direction": "253"}
                            }
                        },
                        "ventilation_blowing": {
                            "key": "blowing_direction",
                            "options": {
                                "60": {"blowing_direction": "60"},
                                "70": {"blowing_direction": "70"},
                                "80": {"blowing_direction": "80"},
                                "90": {"blowing_direction": "90"},
                                "100": {"blowing_direction": "100"},
                                "110": {"blowing_direction": "110"},
                                "120": {"blowing_direction": "120"},
                                "swing": {"blowing_direction": "253"}
                            }
                        },
                        "ventilation_heating": {
                            "key": "blowing_direction",
                            "options": {
                                "60": {"blowing_direction": "60"},
                                "70": {"blowing_direction": "70"},
                                "80": {"blowing_direction": "80"},
                                "90": {"blowing_direction": "90"},
                                "100": {"blowing_direction": "100"},
                                "110": {"blowing_direction": "110"},
                                "120": {"blowing_direction": "120"},
                                "swing": {"blowing_direction": "253"}
                            }
                        },
                        "drying": {
                            "key": "drying_direction",
                            "options": {
                                "60": {"drying_direction": "60"},
                                "70": {"drying_direction": "70"},
                                "80": {"drying_direction": "80"},
                                "90": {"drying_direction": "90"},
                                "100": {"drying_direction": "100"},
                                "110": {"drying_direction": "110"},
                                "120": {"drying_direction": "120"},
                                "swing": {"drying_direction": "253"}
                            }
                        }
                    },
                    "min_temp": 30,
                    "max_temp": 42,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                }
            },
            Platform.LIGHT: {
                "main_light": {
                    "power": "light_mode",
                    "brightness": {"main_light_brightness": [10, 100]},
                    "rationale": ["close_all", "main_light"]
                },
                "night_light": {
                    "power": "light_mode",
                    "brightness": {"night_light_brightness": [5, 30]},
                    "rationale": ["close_all", "night_light"]
                }
            },
            Platform.NUMBER: {
                "radar_induction_closing_time": {
                    "min": 1,
                    "max": 5,
                    "step": 1,
                    "mode": "box",
                    "unit_of_measurement": UnitOfTime.MINUTES
                }
            },
            Platform.SWITCH: {
                "radar_induction_enable": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "wifi_led_enable": {
                    "device_class": SwitchDeviceClass.SWITCH,
                }
            },
            Platform.BINARY_SENSOR: {
                "current_radar_status": {
                    "device_class": BinarySensorDeviceClass.OCCUPANCY
                }
            },
            Platform.SENSOR: {
                "night_light_brightness": {
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "main_light_brightness": {
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "current_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "cur_temperature"
                }
            }
        }
    },
    "M0100054": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.CLIMATE: {
                "bath_heater": {
                    "power": "mode",
                    "hvac_modes": {
                        "off": {"mode": "close_all"}
                    },
                    "preset_modes": {
                        "close": {"mode": "close_all"},
                        "heating": {"mode": "heating"},
                        "bath": {"mode": "bath"},
                        "ventilation": {"mode": "ventilation"},
                        "drying": {"mode": "drying"},
                        "blowing": {"mode": "blowing"},
                        "ventilation_blowing": {"mode": "ventilation,blowing"}
                    },
                    "target_temperature": {
                        "heating": "heating_temperature",
                        "bath": "bath_temperature"
                    },
                    "current_temperature": "current_temperature",
                    "fan_modes": {
                        "ventilation": {
                            "key": "ventilation_speed",
                            "options": {
                                "silent": {"ventilation_speed": "15"},
                                "soft_wind": {"ventilation_speed": "48"},
                                "standard": {"ventilation_speed": "70"},
                                "strong": {"ventilation_speed": "82"},
                                "storm": {"ventilation_speed": "93"}
                            }
                        },
                        "blowing": {
                            "key": "blowing_speed",
                            "options": {
                                "silent": {"blowing_speed": "42"},
                                "soft_wind": {"blowing_speed": "53"},
                                "standard": {"blowing_speed": "70"},
                                "strong": {"blowing_speed": "81"},
                                "storm": {"blowing_speed": "88"}
                            }
                        },
                        "ventilation_blowing": {
                            "key": "blowing_speed",
                            "options": {
                                "silent": {"blowing_speed": "42"},
                                "soft_wind": {"blowing_speed": "53"},
                                "standard": {"blowing_speed": "70"},
                                "strong": {"blowing_speed": "81"},
                                "storm": {"blowing_speed": "88"}
                            }
                        }
                    },
                    "swing_modes": {
                        "heating": {
                            "key": "heating_direction",
                            "options": {
                                "60": {"heating_direction": "60"},
                                "70": {"heating_direction": "70"},
                                "80": {"heating_direction": "80"},
                                "90": {"heating_direction": "90"},
                                "100": {"heating_direction": "100"},
                                "110": {"heating_direction": "110"},
                                "120": {"heating_direction": "120"},
                                "swing": {"heating_direction": "253"}
                            }
                        },
                        "bath": {
                            "key": "bath_direction",
                            "options": {
                                "60": {"bath_direction": "60"},
                                "70": {"bath_direction": "70"},
                                "80": {"bath_direction": "80"},
                                "90": {"bath_direction": "90"},
                                "100": {"bath_direction": "100"},
                                "110": {"bath_direction": "110"},
                                "120": {"bath_direction": "120"},
                                "swing": {"bath_direction": "253"}
                            }
                        },
                        "ventilation_blowing": {
                            "key": "blowing_direction",
                            "options": {
                                "60": {"blowing_direction": "60"},
                                "70": {"blowing_direction": "70"},
                                "80": {"blowing_direction": "80"},
                                "90": {"blowing_direction": "90"},
                                "100": {"blowing_direction": "100"},
                                "110": {"blowing_direction": "110"},
                                "120": {"blowing_direction": "120"},
                                "swing": {"blowing_direction": "253"}
                            }
                        },
                        "blowing": {
                            "key": "blowing_direction",
                            "options": {
                                "60": {"blowing_direction": "60"},
                                "70": {"blowing_direction": "70"},
                                "80": {"blowing_direction": "80"},
                                "90": {"blowing_direction": "90"},
                                "100": {"blowing_direction": "100"},
                                "110": {"blowing_direction": "110"},
                                "120": {"blowing_direction": "120"},
                                "swing": {"blowing_direction": "253"}
                            }
                        },
                        "drying": {
                            "key": "drying_direction",
                            "options": {
                                "60": {"drying_direction": "60"},
                                "70": {"drying_direction": "70"},
                                "80": {"drying_direction": "80"},
                                "90": {"drying_direction": "90"},
                                "100": {"drying_direction": "100"},
                                "110": {"drying_direction": "110"},
                                "120": {"drying_direction": "120"},
                                "swing": {"drying_direction": "253"}
                            }
                        }
                    },
                    "min_temp": 30,
                    "max_temp": 42,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                }
            },
            Platform.LIGHT: {
                "main_light": {
                    "power": "light_mode",
                    "brightness": {"main_light_brightness": [10, 100]},
                    "rationale": ["close_all", "main_light"]
                },
                "night_light": {
                    "power": "light_mode",
                    "brightness": {"night_light_brightness": [5, 30]},
                    "rationale": ["close_all", "night_light"]
                }
            },
            Platform.NUMBER: {
                "radar_induction_closing_time": {
                    "min": 1,
                    "max": 5,
                    "step": 1,
                    "mode": "box",
                    "unit_of_measurement": UnitOfTime.MINUTES
                }
            },
            Platform.SWITCH: {
                "radar_induction_enable": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "wifi_led_enable": {
                    "device_class": SwitchDeviceClass.SWITCH,
                }
            },
            Platform.BINARY_SENSOR: {
                "current_radar_status": {
                    "device_class": BinarySensorDeviceClass.OCCUPANCY
                }
            },
            Platform.SENSOR: {
                "night_light_brightness": {
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "main_light_brightness": {
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "current_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "cur_temperature"
                }
            }
        }
    }
}
