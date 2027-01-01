from custom_components.midea_smart_home.device_mapping._common import *

DEVICE_MAPPING = {
    "default": {
        "rationale": ["off", "on"],
        "initial_query": [
            {},
            {"no_wind_sense"},
            {"prevent_straight_wind"},
            {"prevent_super_cool"},
            {"wind_swing_lr_angle"},
            {"wind_swing_ud_angle"},
            {"group_data_four"},
            {"group_data_five"},
            {"group_data_one"},
            {"group_data_two"},
            {"group_data_seven"}
        ],
        "polling_query": [
            {"indoor_temperature"},
            {"group_data_four"},
            {"group_data_five"},
            {"group_data_one"},
            {"group_data_two"},
            {"group_data_seven"}
        ],
        "centralized": ["buzzer"],
        "calculate":{
            "get": [
                {
                    "lvalue": "[screen_display]",
                    "rvalue": "[screen_display_now]"
                },
            ],
            "set": []
        },
        "entities": {
            Platform.CLIMATE: {
                "air_conditioner": {
                    "power": "power",
                    "hvac_modes": {
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"}
                    },
                    "preset_modes": {
                        "none": {
                            "eco": "off",
                            "comfort_power_save": "off",
                            "prevent_super_cool": "off"
                        },
                        "eco": {"eco": "on"},
                        "comfort": {"comfort_power_save": "on"},
                        "prevent_super_cool": {"prevent_super_cool": "on"}
                    },
                    "swing_modes": {
                        "off": {"wind_swing_lr": "off", "wind_swing_ud": "off"},
                        "both": {"wind_swing_lr": "on", "wind_swing_ud": "on"},
                        "horizontal": {"wind_swing_lr": "on", "wind_swing_ud": "off"},
                        "vertical": {"wind_swing_lr": "off", "wind_swing_ud": "on"},
                    },
                    "fan_modes": {
                        "1": {"wind_speed": 1},
                        "20": {"wind_speed": 20},
                        "40": {"wind_speed": 40},
                        "60": {"wind_speed": 60},
                        "80": {"wind_speed": 80},
                        "100": {"wind_speed": 100},
                        "102": {"wind_speed": 102}
                    },
                    "target_temperature": ["temperature", "small_temperature"],
                    "current_temperature": "indoor_temperature",
                    "current_humidity": "indoor_humidity",
                    "pre_mode": "mode",
                    "aux_heat": "ptc",
                    "min_temp": 16,
                    "max_temp": 30,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_HALVES,
                }
            },
            Platform.FAN: {
                "air_speed": {
                    "power": "power",
                    "speeds": list({"wind_speed": value + 1} for value in range(0, 100)),
                    "strict_preset": True,
                    "preset_modes": {
                        "1%": {"wind_speed": 1},
                        "20%": {"wind_speed": 20},
                        "40%": {"wind_speed": 40},
                        "60%": {"wind_speed": 60},
                        "80%": {"wind_speed": 80},
                        "100%": {"wind_speed": 100},
                        "auto": {"wind_speed": 102}
                    }
                },
                "fresh_air_fan": {
                    "power": "fresh_air",
                    "speeds": list({"fresh_air": "on", "fresh_air_fan_speed": value + 1} for value in range(0, 100)),
                    "preset_modes": {
                        "low": {"fresh_air": "on", "fresh_air_fan_speed": 40},
                        "mid": {"fresh_air": "on", "fresh_air_fan_speed": 60},
                        "high": {"fresh_air": "on", "fresh_air_fan_speed": 80},
                        "strong": {"fresh_air": "on", "fresh_air_fan_speed": 100}
                    }
                }
            },
            Platform.TIME: {
                "power_on_timer": {
                    "target_keys": {
                        "duration": "power_on_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_on_timer": "on"}
                },
                "power_off_timer": {
                    "target_keys": {
                        "duration": "power_off_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_off_timer": "on"}
                }
            },
            Platform.BUTTON: {
                "cancel_power_on_off_timer": {
                    "command": {"power_on_timer": "off", "power_off_timer": "off"}
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "buzzer": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "default_value": "on",
                },
                "screen_display": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "display_on_off"
                },
                "prevent_straight_wind": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [1, 2]
                },
                "dry": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "ac_dry"
                },
                "ptc": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "light_sensitive": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 3]
                },
                "power_saving": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "self_clean": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.SELECT: {
                "wind_swing_ud_angle": {
                    "options": {
                        "off": {"wind_swing_ud_angle": 0},
                        "top": {"wind_swing_ud_angle": 1},
                        "upper": {"wind_swing_ud_angle": 25},
                        "middle": {"wind_swing_ud_angle": 50},
                        "lower": {"wind_swing_ud_angle": 75},
                        "bottom": {"wind_swing_ud_angle": 100}
                    }
                },
                "wind_swing_lr_angle": {
                    "options": {
                        "off": {"wind_swing_lr_angle": 0},
                        "leftmost": {"wind_swing_lr_angle": 1},
                        "left": {"wind_swing_lr_angle": 25},
                        "middle": {"wind_swing_lr_angle": 50},
                        "right": {"wind_swing_lr_angle": 75},
                        "rightmost": {"wind_swing_lr_angle": 100}
                    }
                },
                "no_wind_sense": {
                    "options": {
                        "off": {"no_wind_sense": 0},
                        "up_down_no_wind": {"no_wind_sense": 1},
                        "up_no_wind": {"no_wind_sense": 2},
                        "down_no_wind": {"no_wind_sense": 3},
                    }
                },
                "wind_around": {
                    "options": {
                        "off": {"wind_around": "off"},
                        "up": {"wind_around": "on", "wind_around_ud": 1},
                        "down": {"wind_around": "on", "wind_around_ud": 2}
                    }
                },
                "prevent_straight_wind": {
                    "options": {
                        "off": {"prevent_straight_wind": 1},
                        "up": {"prevent_straight_wind": 2, "prevent_straight_wind_lr": 2},
                        "down": {"prevent_straight_wind": 2, "prevent_straight_wind_lr": 3}
                    }
                },
                "ptc": {
                    "options": {
                        "off": {"ptc": "off"},
                        "mode_1": {"ptc": "on", "ptc_default_rule": 1},
                        "mode_2": {"ptc": "on", "ptc_default_rule": 0}
                    }
                }
            },
            Platform.BINARY_SENSOR: {
                "water_pump_running": {
                    "device_class": BinarySensorDeviceClass.RUNNING
                }
            },
            Platform.SENSOR: {
                "mode": {
                    "device_class": SensorDeviceClass.ENUM,
                },
                "indoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "outdoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_humidity": {
                    "device_class": SensorDeviceClass.HUMIDITY,
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "current_time_power": {
                    "device_class": SensorDeviceClass.POWER,
                    "unit_of_measurement": UnitOfPower.KILO_WATT,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "suggested_display_precision": 1
                },
                "total_power_consumption": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": UnitOfEnergy.KILO_WATT_HOUR,
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 2,
                    "translation_key": "total_elec_value"
                },
                "compressor_frequency": {
                    "device_class": SensorDeviceClass.FREQUENCY,
                    "unit_of_measurement": UnitOfFrequency.HERTZ,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "target_compressor_frequency": {
                    "device_class": SensorDeviceClass.FREQUENCY,
                    "unit_of_measurement": UnitOfFrequency.HERTZ,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_current": {
                    "device_class": SensorDeviceClass.CURRENT,
                    "unit_of_measurement": UnitOfElectricCurrent.AMPERE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_voltage": {
                    "device_class": SensorDeviceClass.VOLTAGE,
                    "unit_of_measurement": UnitOfElectricPotential.VOLT,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "t2_temp": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "condenser_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "discharge_pipe_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_fan_speed": {
                    "unit_of_measurement": "RPM",
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "target_indoor_fan_speed": {
                    "unit_of_measurement": "RPM",
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_power": {
                    "device_class": SensorDeviceClass.POWER,
                    "unit_of_measurement": UnitOfPower.WATT,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    "default_floor_air_conditioner": {
        "rationale": ["off", "on"],
        "initial_query": [
            {},
            {"prevent_super_cool"},
            {"wind_swing_lr_angle"},
            {"wind_swing_ud_angle"},
            {"group_data_four"},
            {"group_data_five"},
            {"group_data_one"},
            {"group_data_two"},
            {"group_data_seven"}
        ],
        "polling_query": [
            {"indoor_temperature"},
            {"group_data_four"},
            {"group_data_five"},
            {"group_data_one"},
            {"group_data_two"},
            {"group_data_seven"}
        ],
        "centralized": ["buzzer"],
        "calculate":{
            "get": [
                {
                    "lvalue": "[screen_display]",
                    "rvalue": "[screen_display_now]"
                },
            ],
            "set": []
        },
        "entities": {
            Platform.CLIMATE: {
                "air_conditioner": {
                    "power": "power",
                    "hvac_modes": {
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"}
                    },
                    "preset_modes": {
                        "none": {
                            "eco": "off",
                            "prevent_super_cool": "off"
                        },
                        "eco": {"eco": "on"},
                        "prevent_super_cool": {"prevent_super_cool": "on"}
                    },
                    "swing_modes": {
                        "off": {"wind_swing_lr": "off", "wind_swing_ud": "off"},
                        "both": {"wind_swing_lr": "on", "wind_swing_ud": "on"},
                        "horizontal": {"wind_swing_lr": "on", "wind_swing_ud": "off"},
                        "vertical": {"wind_swing_lr": "off", "wind_swing_ud": "on"},
                    },
                    "fan_modes": {
                        "1": {"wind_speed": 1},
                        "20": {"wind_speed": 20},
                        "40": {"wind_speed": 40},
                        "60": {"wind_speed": 60},
                        "80": {"wind_speed": 80},
                        "100": {"wind_speed": 100},
                        "102": {"wind_speed": 102}
                    },
                    "target_temperature": ["temperature", "small_temperature"],
                    "current_temperature": "indoor_temperature",
                    "current_humidity": "indoor_humidity",
                    "pre_mode": "mode",
                    "aux_heat": "ptc",
                    "min_temp": 16,
                    "max_temp": 30,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_HALVES,
                }
            },
            Platform.FAN: {
                "air_speed": {
                    "power": "power",
                    "speeds": list({"wind_speed": value + 1} for value in range(0, 100)),
                    "strict_preset": True,
                    "preset_modes": {
                        "1%": {"wind_speed": 1},
                        "20%": {"wind_speed": 20},
                        "40%": {"wind_speed": 40},
                        "60%": {"wind_speed": 60},
                        "80%": {"wind_speed": 80},
                        "100%": {"wind_speed": 100},
                        "auto": {"wind_speed": 102}
                    }
                }
            },
            Platform.TIME: {
                "power_on_timer": {
                    "target_keys": {
                        "duration": "power_on_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_on_timer": "on"}
                },
                "power_off_timer": {
                    "target_keys": {
                        "duration": "power_off_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_off_timer": "on"}
                }
            },
            Platform.BUTTON: {
                "cancel_power_on_off_timer": {
                    "command": {"power_on_timer": "off", "power_off_timer": "off"}
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "buzzer": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "default_value": "on",
                },
                "screen_display": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "display_on_off"
                },
                "prevent_straight_wind": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [1, 2]
                },
                "dry": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "ac_dry"
                },
                "ptc": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "light_sensitive": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 3]
                },
                "power_saving": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "self_clean": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.SELECT: {
                "wind_swing_ud_angle": {
                    "options": {
                        "off": {"wind_swing_ud_angle": 0},
                        "top": {"wind_swing_ud_angle": 1},
                        "upper": {"wind_swing_ud_angle": 25},
                        "middle": {"wind_swing_ud_angle": 50},
                        "lower": {"wind_swing_ud_angle": 75},
                        "bottom": {"wind_swing_ud_angle": 100}
                    }
                },
                "wind_swing_lr_angle": {
                    "options": {
                        "off": {"wind_swing_lr_angle": 0},
                        "leftmost": {"wind_swing_lr_angle": 1},
                        "left": {"wind_swing_lr_angle": 25},
                        "middle": {"wind_swing_lr_angle": 50},
                        "right": {"wind_swing_lr_angle": 75},
                        "rightmost": {"wind_swing_lr_angle": 100}
                    }
                },
                "no_wind_sense": {
                    "options": {
                        "off": {"no_wind_sense": 0},
                        "up_down_no_wind": {"no_wind_sense": 1},
                        "up_no_wind": {"no_wind_sense": 2},
                        "down_no_wind": {"no_wind_sense": 3},
                    }
                },
                "wind_around": {
                    "options": {
                        "off": {"wind_around": "off"},
                        "up": {"wind_around": "on", "wind_around_ud": 1},
                        "down": {"wind_around": "on", "wind_around_ud": 2}
                    }
                },
                "prevent_straight_wind": {
                    "options": {
                        "off": {"prevent_straight_wind": 1},
                        "up": {"prevent_straight_wind": 2, "prevent_straight_wind_lr": 2},
                        "down": {"prevent_straight_wind": 2, "prevent_straight_wind_lr": 3}
                    }
                },
                "ptc": {
                    "options": {
                        "off": {"ptc": "off"},
                        "mode_1": {"ptc": "on", "ptc_default_rule": 1},
                        "mode_2": {"ptc": "on", "ptc_default_rule": 0}
                    }
                }
            },
            Platform.BINARY_SENSOR: {
                "water_pump_running": {
                    "device_class": BinarySensorDeviceClass.RUNNING
                }
            },
            Platform.SENSOR: {
                "mode": {
                    "device_class": SensorDeviceClass.ENUM,
                },
                "indoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "outdoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_humidity": {
                    "device_class": SensorDeviceClass.HUMIDITY,
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "current_time_power": {
                    "device_class": SensorDeviceClass.POWER,
                    "unit_of_measurement": UnitOfPower.KILO_WATT,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "suggested_display_precision": 1
                },
                "total_power_consumption": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": UnitOfEnergy.KILO_WATT_HOUR,
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 2,
                    "translation_key": "total_elec_value"
                },
                "compressor_frequency": {
                    "device_class": SensorDeviceClass.FREQUENCY,
                    "unit_of_measurement": UnitOfFrequency.HERTZ,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "target_compressor_frequency": {
                    "device_class": SensorDeviceClass.FREQUENCY,
                    "unit_of_measurement": UnitOfFrequency.HERTZ,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_current": {
                    "device_class": SensorDeviceClass.CURRENT,
                    "unit_of_measurement": UnitOfElectricCurrent.AMPERE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_voltage": {
                    "device_class": SensorDeviceClass.VOLTAGE,
                    "unit_of_measurement": UnitOfElectricPotential.VOLT,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "t2_temp": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "condenser_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "discharge_pipe_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_fan_speed": {
                    "unit_of_measurement": "RPM",
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "target_indoor_fan_speed": {
                    "unit_of_measurement": "RPM",
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_power": {
                    "device_class": SensorDeviceClass.POWER,
                    "unit_of_measurement": UnitOfPower.WATT,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    "22251693": {
        "rationale": ["off", "on"],
        "initial_query": [
            {},
            {"e0_query"},
            {"screen_display"}
        ],
        "entities": {
            Platform.CLIMATE: {
                "air_conditioner": {
                    "power": "power",
                    "hvac_modes": {
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"}
                    },
                    "preset_modes": {
                        "none": {
                            "cool_power_saving": 0,
                            "quick_cool_heat": 0
                        },
                        "eco": {"cool_power_saving": 1, "quick_cool_heat": 0},
                        "quick_cool_heat": {"quick_cool_heat": 1, "cool_power_saving": 0}
                    },
                    "swing_modes": {
                        "off": {
                            "wind_swing_lr": "off",
                            "wind_swing_lr_left": "off",
                            "wind_swing_lr_right": "off",
                            "wind_swing_ud": "off",
                            "wind_swing_ud_left": "off",
                            "wind_swing_ud_right": "off"
                        },
                        "both": {
                            "wind_swing_lr": "on",
                            "wind_swing_lr_left": "on",
                            "wind_swing_lr_right": "on",
                            "wind_swing_ud": "on",
                            "wind_swing_ud_left": "on",
                            "wind_swing_ud_right": "on"
                        },
                        "horizontal": {
                            "wind_swing_lr": "on",
                            "wind_swing_lr_left": "on",
                            "wind_swing_lr_right": "on",
                            "wind_swing_ud": "off",
                            "wind_swing_ud_left": "off",
                            "wind_swing_ud_right": "off"
                        },
                        "vertical": {
                            "wind_swing_lr": "off",
                            "wind_swing_lr_left": "off",
                            "wind_swing_lr_right": "off",
                            "wind_swing_ud": "on",
                            "wind_swing_ud_left": "on",
                            "wind_swing_ud_right": "on"
                        }
                    },
                    "fan_modes": {
                        "1": {
                            "wind_speed": 1,
                            "wind_speed_right": 1
                        },
                        "20": {
                            "wind_speed": 20,
                            "wind_speed_right": 20
                        },
                        "40": {
                            "wind_speed": 40,
                            "wind_speed_right": 40
                        },
                        "60": {
                            "wind_speed": 60,
                            "wind_speed_right": 60
                        },
                        "80": {
                            "wind_speed": 80,
                            "wind_speed_right": 80
                        },
                        "100": {
                            "wind_speed": 100,
                            "wind_speed_right": 100
                        },
                        "102": {
                            "wind_speed": 102,
                            "wind_speed_right": 102
                        }
                    },
                    "target_temperature": ["temperature", "small_temperature"],
                    "current_temperature": "indoor_temperature",
                    "current_humidity": "indoor_humidity",
                    "pre_mode": "mode",
                    "aux_heat": "ptc",
                    "min_temp": 16,
                    "max_temp": 30,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_HALVES,
                }
            },
            Platform.FAN: {
                "air_speed": {
                    "power": "power",
                    "speeds": list({"wind_speed": value + 1, "wind_speed_right": value + 1} for value in range(0, 100)),
                    "strict_preset": True,
                    "preset_modes": {
                        "1%": {"wind_speed": 1, "wind_speed_right": 1},
                        "20%": {"wind_speed": 20, "wind_speed_right": 20},
                        "40%": {"wind_speed": 40, "wind_speed_right": 40},
                        "60%": {"wind_speed": 60, "wind_speed_right": 60},
                        "80%": {"wind_speed": 80, "wind_speed_right": 80},
                        "100%": {"wind_speed": 100, "wind_speed_right": 100},
                        "auto": {"wind_speed": 102, "wind_speed_right": 102}
                    }
                }
            },
            Platform.TIME: {
                "power_on_timer": {
                    "target_keys": {
                        "duration": "power_on_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_on_timer": "on"}
                },
                "power_off_timer": {
                    "target_keys": {
                        "duration": "power_off_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_off_timer": "on"}
                }
            },
            Platform.BUTTON: {
                "cancel_power_on_off_timer": {
                    "command": {"power_on_timer": "off", "power_off_timer": "off"}
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "screen_display": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 100],
                    "translation_key": "display_on_off"
                },
                "light": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 100]
                },
                "buzzer_all": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                    "translation_key": "buzzer"
                },
                "dry": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "ac_dry"
                },
                "air_remove_odor": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1]
                },
                "rewarming_dry": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1]
                },
                "ptc": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "linkage_2": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1]
                },
                "self_clean": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.SELECT: {
                "no_wind_sense": {
                    "options": {
                        "off": {
                            "no_wind_sense_left": "off",
                            "no_wind_sense_right": "off"
                        },
                        "left_right_no_wind": {
                            "no_wind_sense_left": "on",
                            "no_wind_sense_right": "on"
                        },
                        "left_no_wind": {
                            "no_wind_sense_left": "on",
                            "no_wind_sense_right": "off"
                        },
                        "right_no_wind": {
                            "no_wind_sense_left": "off",
                            "no_wind_sense_right": "on"
                        }
                    }
                },
                "fresh_air": {
                    "options": {
                        "off": {"fresh_air": "off"},
                        "gear_1": {
                            "fresh_air": "on",
                            "fresh_air_mode": 0,
                            "fresh_air_fan_speed": 40
                        },
                        "gear_2": {
                            "fresh_air": "on",
                            "fresh_air_mode": 0,
                            "fresh_air_fan_speed": 60
                        },
                        "gear_3": {
                            "fresh_air": "on",
                            "fresh_air_mode": 0,
                            "fresh_air_fan_speed": 80
                        },
                        "gear_4": {
                            "fresh_air": "on",
                            "fresh_air_mode": 0,
                            "fresh_air_fan_speed": 100
                        },
                        "strong": {
                            "fresh_air": "on",
                            "fresh_air_mode": 0,
                            "fresh_air_fan_speed": 120
                        },
                        "auto": {
                            "fresh_air": "on",
                            "fresh_air_mode": 1
                        }
                    }
                },
                "inner_purifier": {
                    "options": {
                        "off": {"inner_purifier": "off"},
                        "gear_1": {
                            "inner_purifier": "on",
                            "inner_purifier_fan_speed": 40
                        },
                        "gear_2": {
                            "inner_purifier": "on",
                            "inner_purifier_fan_speed": 60
                        },
                        "gear_3": {
                            "inner_purifier": "on",
                            "inner_purifier_fan_speed": 80
                        },
                        "gear_4": {
                            "inner_purifier": "on",
                            "inner_purifier_fan_speed": 100
                        },
                        "strong": {
                            "inner_purifier": "on",
                            "inner_purifier_fan_speed": 120
                        }
                    }
                },
                "humidification": {
                    "options": {
                        "off": {"humidification": 0},
                        "gear_1": {
                            "humidification": 1,
                            "humidification_mode": 0,
                            "humidification_fan_speed": 40
                        },
                        "gear_2": {
                            "humidification": 1,
                            "humidification_mode": 0,
                            "humidification_fan_speed": 60
                        },
                        "gear_3": {
                            "humidification": 1,
                            "humidification_mode": 0,
                            "humidification_fan_speed": 80
                        },
                        "gear_4": {
                            "humidification": 1,
                            "humidification_mode": 0,
                            "humidification_fan_speed": 100
                        },
                        "strong": {
                            "humidification": 1,
                            "humidification_mode": 0,
                            "humidification_fan_speed": 120
                        },
                        "auto": {
                            "humidification": 1,
                            "humidification_mode": 1
                        }
                    }
                },
                "degerming": {
                    "options": {
                        "off": {"degerming": "off", "remove_odor": "off"},
                        "standard": {
                            "degerming": "on",
                            "remove_odor": "on",
                            "remove_odor_fan_speed": 40
                        },
                        "strong": {
                            "degerming": "on",
                            "remove_odor": "on",
                            "remove_odor_fan_speed": 100
                        }
                    }
                },
                "wind_speed_left": {
                    "options": {
                        "20": {"wind_speed": 20},
                        "40": {"wind_speed": 40},
                        "60": {"wind_speed": 60},
                        "80": {"wind_speed": 80},
                        "100": {"wind_speed": 100},
                        "auto": {"wind_speed": 102}
                    }
                },
                "wind_speed_right": {
                    "options": {
                        "20": {"wind_speed_right": 20},
                        "40": {"wind_speed_right": 40},
                        "60": {"wind_speed_right": 60},
                        "80": {"wind_speed_right": 80},
                        "100": {"wind_speed_right": 100},
                        "auto": {"wind_speed_right": 102}
                    }
                },
                "wind_swing_left": {
                    "options": {
                        "off": {
                            "wind_swing_lr_left": "off",
                            "wind_swing_ud_left": "off"
                        },
                        "horizontal": {
                            "wind_swing_lr_left": "on",
                            "wind_swing_ud_left": "off"
                        },
                        "vertical": {
                            "wind_swing_lr_left": "off",
                            "wind_swing_ud_left": "on"
                        },
                        "both": {
                            "wind_swing_lr_left": "on",
                            "wind_swing_ud_left": "on"
                        }
                    }
                },
                "wind_swing_right": {
                    "options": {
                        "off": {
                            "wind_swing_lr_right": "off",
                            "wind_swing_ud_right": "off"
                        },
                        "horizontal": {
                            "wind_swing_lr_right": "on",
                            "wind_swing_ud_right": "off"
                        },
                        "vertical": {
                            "wind_swing_lr_right": "off",
                            "wind_swing_ud_right": "on"
                        },
                        "both": {
                            "wind_swing_lr_right": "on",
                            "wind_swing_ud_right": "on"
                        }
                    }
                }
            },
            Platform.SENSOR: {
                "mode": {
                    "device_class": SensorDeviceClass.ENUM,
                },
                "indoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_humidity": {
                    "device_class": SensorDeviceClass.HUMIDITY,
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_co2": {
                    "device_class": SensorDeviceClass.CO2,
                    "unit_of_measurement": CONCENTRATION_PARTS_PER_MILLION,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "outdoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "tvoc_density": {
                    "device_class": SensorDeviceClass.VOLATILE_ORGANIC_COMPOUNDS,
                    "unit_of_measurement": CONCENTRATION_MICROGRAMS_PER_CUBIC_METER,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    "22259041": {
        "rationale": ["off", "on"],
        "initial_query": [
            {},
            {"prevent_super_cool"},
            {"wind_swing_lr_angle"},
            {"wind_swing_ud_angle"},
            {"fresh_air"},
            {"fresh_filter_time_use"},
            {"fresh_air_fan_speed"},
            {"fresh_air_mode_two"},
            {"inner_purifier"},
            {"inner_purifier_fan_speed"},
            {"group_data_four"},
            {"group_data_five"},
            {"group_data_one"},
            {"group_data_two"},
            {"group_data_seven"}
        ],
        "polling_query": [
            {"indoor_temperature"},
            {"group_data_four"},
            {"group_data_five"},
            {"group_data_one"},
            {"group_data_two"},
            {"group_data_seven"}
        ],
        "centralized": ["buzzer"],
        "calculate":{
            "get": [
                {
                    "lvalue": "[screen_display]",
                    "rvalue": "[screen_display_now]"
                },
            ],
            "set": []
        },
        "entities": {
            Platform.CLIMATE: {
                "air_conditioner": {
                    "power": "power",
                    "hvac_modes": {
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"}
                    },
                    "preset_modes": {
                        "none": {
                            "eco": "off",
                            "prevent_super_cool": "off"
                        },
                        "eco": {"eco": "on"},
                        "prevent_super_cool": {"prevent_super_cool": "on"}
                    },
                    "swing_modes": {
                        "off": {"wind_swing_lr": "off", "wind_swing_ud": "off"},
                        "both": {"wind_swing_lr": "on", "wind_swing_ud": "on"},
                        "horizontal": {"wind_swing_lr": "on", "wind_swing_ud": "off"},
                        "vertical": {"wind_swing_lr": "off", "wind_swing_ud": "on"},
                    },
                    "fan_modes": {
                        "1": {"wind_speed": 1},
                        "20": {"wind_speed": 20},
                        "40": {"wind_speed": 40},
                        "60": {"wind_speed": 60},
                        "80": {"wind_speed": 80},
                        "100": {"wind_speed": 100},
                        "102": {"wind_speed": 102}
                    },
                    "target_temperature": ["temperature", "small_temperature"],
                    "current_temperature": "indoor_temperature",
                    "current_humidity": "indoor_humidity",
                    "pre_mode": "mode",
                    "aux_heat": "ptc",
                    "min_temp": 16,
                    "max_temp": 30,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_HALVES,
                }
            },
            Platform.FAN: {
                "air_speed": {
                    "power": "power",
                    "speeds": list({"wind_speed": value + 1} for value in range(0, 100)),
                    "strict_preset": True,
                    "preset_modes": {
                        "1%": {"wind_speed": 1},
                        "20%": {"wind_speed": 20},
                        "40%": {"wind_speed": 40},
                        "60%": {"wind_speed": 60},
                        "80%": {"wind_speed": 80},
                        "100%": {"wind_speed": 100},
                        "auto": {"wind_speed": 102}
                    }
                },
                "fresh_air_fan": {
                    "power": "fresh_air",
                    "speeds": list({"fresh_air": "on","fresh_air_fan_speed": value + 1} for value in range(0, 100)),
                    "preset_modes": {
                        "low": {"fresh_air": "on", "fresh_air_fan_speed": 40},
                        "mid": {"fresh_air": "on", "fresh_air_fan_speed": 60},
                        "high": {"fresh_air": "on", "fresh_air_fan_speed": 80},
                        "strong": {"fresh_air": "on", "fresh_air_fan_speed": 100}
                    }
                },
                "inner_purifier_fan": {
                    "power": "inner_purifier",
                    "speeds": list({"inner_purifier": "on","inner_purifier_fan_speed": value + 1} for value in range(0, 100)),
                    "preset_modes": {
                        "low": {"inner_purifier": "on", "inner_purifier_fan_speed": 40},
                        "mid": {"inner_purifier": "on", "inner_purifier_fan_speed": 60},
                        "high": {"inner_purifier": "on", "inner_purifier_fan_speed": 80},
                        "strong": {"inner_purifier": "on", "inner_purifier_fan_speed": 100}
                    }
                }
            },
            Platform.TIME: {
                "power_on_timer": {
                    "target_keys": {
                        "duration": "power_on_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_on_timer": "on"}
                },
                "power_off_timer": {
                    "target_keys": {
                        "duration": "power_off_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_off_timer": "on"}
                }
            },
            Platform.BUTTON: {
                "fresh_filter_reset": {
                    "command": {"fresh_filter_reset": 1}
                },
                "cancel_power_on_off_timer": {
                    "command": {"power_on_timer": "off", "power_off_timer": "off"}
                }
            },
            Platform.SWITCH: {
                "buzzer": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "default_value": "on",
                },
                "screen_display": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "display_on_off"
                },
                "dry": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "ac_dry"
                },
                "ptc": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "self_clean": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.SELECT: {
                "whirl_wind": {
                    "options": {
                        "off": {
                            "whirl_wind_left": 1,
                            "whirl_wind_right": 1
                        },
                        "left_right_whirl_wind": {
                            "whirl_wind_left": 2,
                            "whirl_wind_right": 2
                        },
                        "left_whirl_wind": {
                            "whirl_wind_left": 2,
                            "whirl_wind_right": 1
                        },
                        "right_whirl_wind": {
                            "whirl_wind_left": 1,
                            "whirl_wind_right": 2
                        }
                    }
                },
                "wind_swing_ud_angle": {
                    "options": {
                        "off": {"wind_swing_ud_angle": 0},
                        "top": {"wind_swing_ud_angle": 1},
                        "upper": {"wind_swing_ud_angle": 25},
                        "middle": {"wind_swing_ud_angle": 50},
                        "lower": {"wind_swing_ud_angle": 75},
                        "bottom": {"wind_swing_ud_angle": 100}
                    }
                },
                "wind_swing_lr_angle": {
                    "options": {
                        "off": {"wind_swing_lr_angle": 0},
                        "leftmost": {"wind_swing_lr_angle": 1},
                        "left": {"wind_swing_lr_angle": 25},
                        "middle": {"wind_swing_lr_angle": 50},
                        "right": {"wind_swing_lr_angle": 75},
                        "rightmost": {"wind_swing_lr_angle": 100}
                    }
                },
                "fresh_air_mode_two": {
                    "options": {
                        "outside": {"fresh_air_mode_two": 0},
                        "inside": {"fresh_air_mode_two": 8}
                    }
                }
            },
            Platform.BINARY_SENSOR: {
                "water_pump_running": {
                    "device_class": BinarySensorDeviceClass.RUNNING
                }
            },
            Platform.SENSOR: {
                "mode": {
                    "device_class": SensorDeviceClass.ENUM,
                },
                "indoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_humidity": {
                    "device_class": SensorDeviceClass.HUMIDITY,
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "fresh_filter_time_use": {
                    "state_class": SensorStateClass.MEASUREMENT,
                    "unit_of_measurement": UnitOfTime.HOURS
                },
                "current_time_power": {
                    "device_class": SensorDeviceClass.POWER,
                    "unit_of_measurement": UnitOfPower.KILO_WATT,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "suggested_display_precision": 1
                },
                "total_power_consumption": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": UnitOfEnergy.KILO_WATT_HOUR,
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 2,
                    "translation_key": "total_elec_value"
                },
                "compressor_frequency": {
                    "device_class": SensorDeviceClass.FREQUENCY,
                    "unit_of_measurement": UnitOfFrequency.HERTZ,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "target_compressor_frequency": {
                    "device_class": SensorDeviceClass.FREQUENCY,
                    "unit_of_measurement": UnitOfFrequency.HERTZ,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_current": {
                    "device_class": SensorDeviceClass.CURRENT,
                    "unit_of_measurement": UnitOfElectricCurrent.AMPERE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_voltage": {
                    "device_class": SensorDeviceClass.VOLTAGE,
                    "unit_of_measurement": UnitOfElectricPotential.VOLT,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "t2_temp": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "condenser_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "discharge_pipe_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_fan_speed": {
                    "unit_of_measurement": "RPM",
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "target_indoor_fan_speed": {
                    "unit_of_measurement": "RPM",
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_power": {
                    "device_class": SensorDeviceClass.POWER,
                    "unit_of_measurement": UnitOfPower.WATT,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    "22011719": {
        "rationale": ["off", "on"],
        "initial_query": [
            {},
            {"wind_swing_lr_angle"},
            {"wind_swing_ud_angle"},
            {"group_data_four"},
            {"group_data_five"},
            {"group_data_one"},
            {"group_data_two"},
            {"group_data_seven"}
        ],
        "polling_query": [
            {"indoor_temperature"},
            {"group_data_four"},
            {"group_data_five"},
            {"group_data_one"},
            {"group_data_two"},
            {"group_data_seven"}
        ],
        "centralized": ["buzzer"],
        "calculate":{
            "get": [
                {
                    "lvalue": "[screen_display]",
                    "rvalue": "[screen_display_now]"
                },
            ],
            "set": []
        },
        "entities": {
            Platform.CLIMATE: {
                "air_conditioner": {
                    "power": "power",
                    "hvac_modes": {
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"}
                    },
                    "swing_modes": {
                        "off": {"wind_swing_lr": "off", "wind_swing_ud": "off"},
                        "both": {"wind_swing_lr": "on", "wind_swing_ud": "on"},
                        "horizontal": {"wind_swing_lr": "on", "wind_swing_ud": "off"},
                        "vertical": {"wind_swing_lr": "off", "wind_swing_ud": "on"},
                    },
                    "fan_modes": {
                        "1": {"wind_speed": 1},
                        "20": {"wind_speed": 20},
                        "40": {"wind_speed": 40},
                        "60": {"wind_speed": 60},
                        "80": {"wind_speed": 80},
                        "100": {"wind_speed": 100},
                        "102": {"wind_speed": 102}
                    },
                    "target_temperature": ["temperature", "small_temperature"],
                    "current_temperature": "indoor_temperature",
                    "current_humidity": "indoor_humidity",
                    "pre_mode": "mode",
                    "aux_heat": "ptc",
                    "min_temp": 16,
                    "max_temp": 30,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_HALVES,
                }
            },
            Platform.FAN: {
                "air_speed": {
                    "power": "power",
                    "speeds": list({"wind_speed": value + 1} for value in range(0, 100)),
                    "strict_preset": True,
                    "preset_modes": {
                        "1%": {"wind_speed": 1},
                        "20%": {"wind_speed": 20},
                        "40%": {"wind_speed": 40},
                        "60%": {"wind_speed": 60},
                        "80%": {"wind_speed": 80},
                        "100%": {"wind_speed": 100},
                        "auto": {"wind_speed": 102}
                    }
                }
            },
            Platform.TIME: {
                "power_on_timer": {
                    "target_keys": {
                        "duration": "power_on_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_on_timer": "on"}
                },
                "power_off_timer": {
                    "target_keys": {
                        "duration": "power_off_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_off_timer": "on"}
                }
            },
            Platform.BUTTON: {
                "cancel_power_on_off_timer": {
                    "command": {"power_on_timer": "off", "power_off_timer": "off"}
                }
            },
            Platform.SWITCH: {
                "buzzer": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "default_value": "on",
                },
                "screen_display": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "display_on_off"
                },
                "dry": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "ac_dry"
                },
                "ptc": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "self_clean": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.SELECT: {
                "wind_swing_ud_angle": {
                    "options": {
                        "off": {"wind_swing_ud_angle": 0},
                        "top": {"wind_swing_ud_angle": 1},
                        "upper": {"wind_swing_ud_angle": 25},
                        "middle": {"wind_swing_ud_angle": 50},
                        "lower": {"wind_swing_ud_angle": 75},
                        "bottom": {"wind_swing_ud_angle": 100}
                    }
                },
                "wind_swing_lr_angle": {
                    "options": {
                        "off": {"wind_swing_lr_angle": 0},
                        "leftmost": {"wind_swing_lr_angle": 1},
                        "left": {"wind_swing_lr_angle": 25},
                        "middle": {"wind_swing_lr_angle": 50},
                        "right": {"wind_swing_lr_angle": 75},
                        "rightmost": {"wind_swing_lr_angle": 100}
                    }
                }
            },
            Platform.BINARY_SENSOR: {
                "water_pump_running": {
                    "device_class": BinarySensorDeviceClass.RUNNING
                }
            },
            Platform.SENSOR: {
                "mode": {
                    "device_class": SensorDeviceClass.ENUM,
                },
                "indoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "outdoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_humidity": {
                    "device_class": SensorDeviceClass.HUMIDITY,
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "current_time_power": {
                    "device_class": SensorDeviceClass.POWER,
                    "unit_of_measurement": UnitOfPower.KILO_WATT,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "suggested_display_precision": 1
                },
                "total_power_consumption": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": UnitOfEnergy.KILO_WATT_HOUR,
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 2,
                    "translation_key": "total_elec_value"
                },
                "compressor_frequency": {
                    "device_class": SensorDeviceClass.FREQUENCY,
                    "unit_of_measurement": UnitOfFrequency.HERTZ,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "target_compressor_frequency": {
                    "device_class": SensorDeviceClass.FREQUENCY,
                    "unit_of_measurement": UnitOfFrequency.HERTZ,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_current": {
                    "device_class": SensorDeviceClass.CURRENT,
                    "unit_of_measurement": UnitOfElectricCurrent.AMPERE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_voltage": {
                    "device_class": SensorDeviceClass.VOLTAGE,
                    "unit_of_measurement": UnitOfElectricPotential.VOLT,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "t2_temp": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "condenser_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "discharge_pipe_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_fan_speed": {
                    "unit_of_measurement": "RPM",
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "target_indoor_fan_speed": {
                    "unit_of_measurement": "RPM",
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_power": {
                    "device_class": SensorDeviceClass.POWER,
                    "unit_of_measurement": UnitOfPower.WATT,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    "default_wall_air_conditioner": {
        "rationale": ["off", "on"],
        "initial_query": [
            {},
            {"no_wind_sense"},
            {"prevent_straight_wind"},
            {"prevent_super_cool"},
            {"wind_swing_lr_angle"},
            {"wind_swing_ud_angle"},
            {"group_data_four"},
            {"group_data_five"},
            {"group_data_one"},
            {"group_data_two"},
            {"group_data_seven"}
        ],
        "polling_query": [
            {"indoor_temperature"},
            {"group_data_four"},
            {"group_data_five"},
            {"group_data_one"},
            {"group_data_two"},
            {"group_data_seven"}
        ],
        "centralized": ["buzzer_all"],
        "calculate":{
            "get": [
                {
                    "lvalue": "[screen_display]",
                    "rvalue": "[screen_display_now]"
                },
            ],
            "set": []
        },
        "entities": {
            Platform.CLIMATE: {
                "air_conditioner": {
                    "power": "power",
                    "hvac_modes": {
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"}
                    },
                    "preset_modes": {
                        "none": {
                            "eco": "off",
                            "comfort_power_save": "off",
                            "prevent_super_cool": "off"
                        },
                        "eco": {"eco": "on"},
                        "comfort": {"comfort_power_save": "on"},
                        "prevent_super_cool": {"prevent_super_cool": "on"}
                    },
                    "swing_modes": {
                        "off": {"wind_swing_lr": "off", "wind_swing_ud": "off"},
                        "both": {"wind_swing_lr": "on", "wind_swing_ud": "on"},
                        "horizontal": {"wind_swing_lr": "on", "wind_swing_ud": "off"},
                        "vertical": {"wind_swing_lr": "off", "wind_swing_ud": "on"},
                    },
                    "fan_modes": {
                        "1": {"wind_speed": 1},
                        "20": {"wind_speed": 20},
                        "40": {"wind_speed": 40},
                        "60": {"wind_speed": 60},
                        "80": {"wind_speed": 80},
                        "100": {"wind_speed": 100},
                        "102": {"wind_speed": 102}
                    },
                    "target_temperature": ["temperature", "small_temperature"],
                    "current_temperature": "indoor_temperature",
                    "current_humidity": "indoor_humidity",
                    "pre_mode": "mode",
                    "aux_heat": "ptc",
                    "min_temp": 16,
                    "max_temp": 30,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_HALVES,
                }
            },
            Platform.FAN: {
                "air_speed": {
                    "power": "power",
                    "speeds": list({"wind_speed": value + 1} for value in range(0, 100)),
                    "strict_preset": True,
                    "preset_modes": {
                        "1%": {"wind_speed": 1},
                        "20%": {"wind_speed": 20},
                        "40%": {"wind_speed": 40},
                        "60%": {"wind_speed": 60},
                        "80%": {"wind_speed": 80},
                        "100%": {"wind_speed": 100},
                        "auto": {"wind_speed": 102}
                    }
                },
                "fresh_air_fan": {
                    "power": "fresh_air",
                    "speeds": list({"fresh_air": "on", "fresh_air_fan_speed": value + 1} for value in range(0, 100)),
                    "preset_modes": {
                        "low": {"fresh_air": "on", "fresh_air_fan_speed": 40},
                        "mid": {"fresh_air": "on", "fresh_air_fan_speed": 60},
                        "high": {"fresh_air": "on", "fresh_air_fan_speed": 80},
                        "strong": {"fresh_air": "on", "fresh_air_fan_speed": 100}
                    }
                }
            },
            Platform.TIME: {
                "power_on_timer": {
                    "target_keys": {
                        "duration": "power_on_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_on_timer": "on"}
                },
                "power_off_timer": {
                    "target_keys": {
                        "duration": "power_off_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_off_timer": "on"}
                }
            },
            Platform.BUTTON: {
                "cancel_power_on_off_timer": {
                    "command": {"power_on_timer": "off", "power_off_timer": "off"}
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "buzzer_all": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                        "translation_key": "buzzer"
                },
                "screen_display": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "display_on_off"
                },
                "prevent_straight_wind": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [1, 2]
                },
                "dry": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "ac_dry"
                },
                "ptc": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "light_sensitive": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 3]
                },
                "power_saving": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "self_clean": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.SELECT: {
                "wind_swing_ud_angle": {
                    "options": {
                        "off": {"wind_swing_ud_angle": 0},
                        "top": {"wind_swing_ud_angle": 1},
                        "upper": {"wind_swing_ud_angle": 25},
                        "middle": {"wind_swing_ud_angle": 50},
                        "lower": {"wind_swing_ud_angle": 75},
                        "bottom": {"wind_swing_ud_angle": 100}
                    }
                },
                "wind_swing_lr_angle": {
                    "options": {
                        "off": {"wind_swing_lr_angle": 0},
                        "leftmost": {"wind_swing_lr_angle": 1},
                        "left": {"wind_swing_lr_angle": 25},
                        "middle": {"wind_swing_lr_angle": 50},
                        "right": {"wind_swing_lr_angle": 75},
                        "rightmost": {"wind_swing_lr_angle": 100}
                    }
                },
                "no_wind_sense": {
                    "options": {
                        "off": {"no_wind_sense": 0},
                        "up_down_no_wind": {"no_wind_sense": 1},
                        "up_no_wind": {"no_wind_sense": 2},
                        "down_no_wind": {"no_wind_sense": 3},
                    }
                },
                "wind_around": {
                    "options": {
                        "off": {"wind_around": "off"},
                        "up": {"wind_around": "on", "wind_around_ud": 1},
                        "down": {"wind_around": "on", "wind_around_ud": 2}
                    }
                },
                "prevent_straight_wind": {
                    "options": {
                        "off": {"prevent_straight_wind": 1},
                        "up": {"prevent_straight_wind": 2, "prevent_straight_wind_lr": 2},
                        "down": {"prevent_straight_wind": 2, "prevent_straight_wind_lr": 3}
                    }
                },
                "ptc": {
                    "options": {
                        "off": {"ptc": "off"},
                        "mode_1": {"ptc": "on", "ptc_default_rule": 1},
                        "mode_2": {"ptc": "on", "ptc_default_rule": 0}
                    }
                }
            },
            Platform.BINARY_SENSOR: {
                "water_pump_running": {
                    "device_class": BinarySensorDeviceClass.RUNNING
                }
            },
            Platform.SENSOR: {
                "mode": {
                    "device_class": SensorDeviceClass.ENUM,
                },
                "indoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "outdoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_humidity": {
                    "device_class": SensorDeviceClass.HUMIDITY,
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "current_time_power": {
                    "device_class": SensorDeviceClass.POWER,
                    "unit_of_measurement": UnitOfPower.KILO_WATT,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "suggested_display_precision": 1
                },
                "total_power_consumption": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": UnitOfEnergy.KILO_WATT_HOUR,
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 2,
                    "translation_key": "total_elec_value"
                },
                "compressor_frequency": {
                    "device_class": SensorDeviceClass.FREQUENCY,
                    "unit_of_measurement": UnitOfFrequency.HERTZ,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "target_compressor_frequency": {
                    "device_class": SensorDeviceClass.FREQUENCY,
                    "unit_of_measurement": UnitOfFrequency.HERTZ,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_current": {
                    "device_class": SensorDeviceClass.CURRENT,
                    "unit_of_measurement": UnitOfElectricCurrent.AMPERE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_voltage": {
                    "device_class": SensorDeviceClass.VOLTAGE,
                    "unit_of_measurement": UnitOfElectricPotential.VOLT,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "t2_temp": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "condenser_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "discharge_pipe_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_fan_speed": {
                    "unit_of_measurement": "RPM",
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "target_indoor_fan_speed": {
                    "unit_of_measurement": "RPM",
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_power": {
                    "device_class": SensorDeviceClass.POWER,
                    "unit_of_measurement": UnitOfPower.WATT,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    "22013249": {
        "rationale": ["off", "on"],
        "initial_query": [
            {},
            {"e0_query"},
            {"screen_display"},
            {"smart_dry_value"},
            {"group_data_four"},
            {"group_data_one"},
            {"group_data_two"},
            {"group_data_seven"}
        ],
        "polling_query": [
            {"e0_query"},
            {"smart_dry_value"},
            {"group_data_four"},
            {"group_data_one"},
            {"group_data_two"},
            {"group_data_seven"}
        ],
        "entities": {
            Platform.CLIMATE: {
                "air_conditioner": {
                    "power": "power",
                    "hvac_modes": {
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"}
                    },
                    "preset_modes": {
                        "none": {"cool_power_saving": 0},
                        "eco": {"cool_power_saving": 1}
                    },
                    "swing_modes": {
                        "off": {
                            "wind_swing_lr": "off",
                            "wind_swing_lr_left": "off",
                            "wind_swing_lr_right": "off",
                            "wind_swing_ud": "off",
                            "wind_swing_ud_left": "off",
                            "wind_swing_ud_right": "off"
                        },
                        "both": {
                            "wind_swing_lr": "on",
                            "wind_swing_lr_left": "on",
                            "wind_swing_lr_right": "on",
                            "wind_swing_ud": "on",
                            "wind_swing_ud_left": "on",
                            "wind_swing_ud_right": "on"
                        },
                        "horizontal": {
                            "wind_swing_lr": "on",
                            "wind_swing_lr_left": "on",
                            "wind_swing_lr_right": "on",
                            "wind_swing_ud": "off",
                            "wind_swing_ud_left": "off",
                            "wind_swing_ud_right": "off"
                        },
                        "vertical": {
                            "wind_swing_lr": "off",
                            "wind_swing_lr_left": "off",
                            "wind_swing_lr_right": "off",
                            "wind_swing_ud": "on",
                            "wind_swing_ud_left": "on",
                            "wind_swing_ud_right": "on"
                        }
                    },
                    "fan_modes": {
                        "1": {"wind_speed": 1},
                        "20": {"wind_speed": 20},
                        "40": {"wind_speed": 40},
                        "60": {"wind_speed": 60},
                        "80": {"wind_speed": 80},
                        "100": {"wind_speed": 100},
                        "102": {"wind_speed": 102}
                    },
                    "target_temperature": ["temperature", "small_temperature"],
                    "current_temperature": "indoor_temperature",
                    "current_humidity": "indoor_humidity",
                    "pre_mode": "mode",
                    "aux_heat": "ptc",
                    "min_temp": 16,
                    "max_temp": 30,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_HALVES,
                }
            },
            Platform.FAN: {
                "air_speed": {
                    "power": "power",
                    "speeds": list({"wind_speed": value + 1} for value in range(0, 100)),
                    "strict_preset": True,
                    "preset_modes": {
                        "1%": {"wind_speed": 1},
                        "20%": {"wind_speed": 20},
                        "40%": {"wind_speed": 40},
                        "60%": {"wind_speed": 60},
                        "80%": {"wind_speed": 80},
                        "100%": {"wind_speed": 100},
                        "auto": {"wind_speed": 102}
                    }
                }
            },
            Platform.HUMIDIFIER: {
                "smart_dehumidifier": {
                    "device_class": HumidifierDeviceClass.DEHUMIDIFIER,
                    "power": "mode",
                    "rationale": ["dry", "smart_dry"],
                    "target_humidity": "smart_dry_value",
                    "current_humidity": "indoor_humidity",
                    "min_humidity": 30,
                    "max_humidity": 90,
                    "target_humidity_step": 1,
                    "mode": "mode",
                    "modes": {
                        "auto": {"mode": "smart_dry", "smart_dry_value": 101},
                        "30": {"mode": "smart_dry", "smart_dry_value": 30},
                        "35": {"mode": "smart_dry", "smart_dry_value": 40},
                        "40": {"mode": "smart_dry", "smart_dry_value": 40},
                        "45": {"mode": "smart_dry", "smart_dry_value": 45},
                        "50": {"mode": "smart_dry", "smart_dry_value": 50},
                        "55": {"mode": "smart_dry", "smart_dry_value": 55},
                        "60": {"mode": "smart_dry", "smart_dry_value": 60},
                        "65": {"mode": "smart_dry", "smart_dry_value": 65},
                        "70": {"mode": "smart_dry", "smart_dry_value": 70},
                        "75": {"mode": "smart_dry", "smart_dry_value": 75},
                        "80": {"mode": "smart_dry", "smart_dry_value": 80},
                        "85": {"mode": "smart_dry", "smart_dry_value": 85},
                        "90": {"mode": "smart_dry", "smart_dry_value": 90}
                    }
                }
            },
            Platform.TIME: {
                "power_on_timer": {
                    "target_keys": {
                        "duration": "power_on_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_on_timer": "on"}
                },
                "power_off_timer": {
                    "target_keys": {
                        "duration": "power_off_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_off_timer": "on"}
                }
            },
            Platform.BUTTON: {
                "cancel_power_on_off_timer": {
                    "command": {"power_on_timer": "off", "power_off_timer": "off"}
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "screen_display": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 100],
                    "translation_key": "display_on_off"
                },
                "buzzer_all": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                    "translation_key": "buzzer"
                },
                "dry": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "ac_dry"
                },
                "air_remove_odor": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1]
                },
                "ptc": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "linkage_2": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1]
                },
                "no_wind_sense": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1]
                },
                "no_wind_sense_judge_param": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1]
                },
                "degerming": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "light_sensitive": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 3]
                },
                "prevent_straight_wind": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [1, 2]
                },
                "self_clean": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.SELECT: {
                "fresh_air": {
                    "options": {
                        "off": {"fresh_air": "off"},
                        "gear_1": {
                            "fresh_air": "on",
                            "fresh_air_fan_speed": 40
                        },
                        "gear_2": {
                            "fresh_air": "on",
                            "fresh_air_fan_speed": 60
                        },
                        "gear_3": {
                            "fresh_air": "on",
                            "fresh_air_fan_speed": 80
                        },
                        "gear_4": {
                            "fresh_air": "on",
                            "fresh_air_fan_speed": 100
                        }
                    }
                },
                "inner_purifier": {
                    "options": {
                        "off": {"inner_purifier": "off"},
                        "gear_1": {
                            "inner_purifier": "on",
                            "inner_purifier_fan_speed": 40
                        },
                        "gear_2": {
                            "inner_purifier": "on",
                            "inner_purifier_fan_speed": 60
                        },
                        "gear_3": {
                            "inner_purifier": "on",
                            "inner_purifier_fan_speed": 80
                        },
                        "gear_4": {
                            "inner_purifier": "on",
                            "inner_purifier_fan_speed": 100
                        }
                    }
                },
                "moisturizing": {
                    "options": {
                        "off": {"moisturizing": 0},
                        "gear_1": {
                            "moisturizing": 1,
                            "moisturizing_fan_speed": 40
                        },
                        "gear_2": {
                            "moisturizing": 1,
                            "moisturizing_fan_speed": 60
                        },
                        "gear_3": {
                            "moisturizing": 1,
                            "moisturizing_fan_speed": 80
                        },
                        "gear_4": {
                            "moisturizing": 1,
                            "moisturizing_fan_speed": 100
                        }
                    }
                }
            },
            Platform.BINARY_SENSOR: {
                "water_pump_running": {
                    "device_class": BinarySensorDeviceClass.RUNNING
                }
            },
            Platform.SENSOR: {
                "mode": {
                    "device_class": SensorDeviceClass.ENUM,
                },
                "indoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_humidity": {
                    "device_class": SensorDeviceClass.HUMIDITY,
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "outdoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "current_time_power": {
                    "device_class": SensorDeviceClass.POWER,
                    "unit_of_measurement": UnitOfPower.KILO_WATT,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "suggested_display_precision": 1
                },
                "total_power_consumption": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": UnitOfEnergy.KILO_WATT_HOUR,
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 2,
                    "translation_key": "total_elec_value"
                },
                "compressor_frequency": {
                    "device_class": SensorDeviceClass.FREQUENCY,
                    "unit_of_measurement": UnitOfFrequency.HERTZ,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "target_compressor_frequency": {
                    "device_class": SensorDeviceClass.FREQUENCY,
                    "unit_of_measurement": UnitOfFrequency.HERTZ,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_current": {
                    "device_class": SensorDeviceClass.CURRENT,
                    "unit_of_measurement": UnitOfElectricCurrent.AMPERE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_voltage": {
                    "device_class": SensorDeviceClass.VOLTAGE,
                    "unit_of_measurement": UnitOfElectricPotential.VOLT,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "t2_temp": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "condenser_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "discharge_pipe_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_fan_speed": {
                    "unit_of_measurement": "RPM",
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "target_indoor_fan_speed": {
                    "unit_of_measurement": "RPM",
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_power": {
                    "device_class": SensorDeviceClass.POWER,
                    "unit_of_measurement": UnitOfPower.WATT,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    "22019053": {
        "rationale": ["off", "on"],
        "initial_query": [
            {},
            {"no_wind_sense"},
            {"prevent_straight_wind"},
            {"prevent_super_cool"},
            {"wind_swing_lr_angle"},
            {"wind_swing_ud_angle"},
            {"fresh_air"},
            {"fresh_filter_time_use"},
            {"fresh_air_fan_speed"},
            {"group_data_four"},
            {"group_data_five"},
            {"group_data_one"},
            {"group_data_two"},
            {"group_data_seven"}
        ],
        "polling_query": [
            {"indoor_temperature"},
            {"group_data_four"},
            {"group_data_five"},
            {"group_data_one"},
            {"group_data_two"},
            {"group_data_seven"}
        ],
        "centralized": ["buzzer"],
        "calculate":{
            "get": [
                {
                    "lvalue": "[screen_display]",
                    "rvalue": "[screen_display_now]"
                },
            ],
            "set": []
        },
        "entities": {
            Platform.CLIMATE: {
                "air_conditioner": {
                    "power": "power",
                    "hvac_modes": {
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"}
                    },
                    "preset_modes": {
                        "none": {
                            "eco": "off",
                            "comfort_power_save": "off",
                            "prevent_super_cool": "off"
                        },
                        "eco": {"eco": "on"},
                        "comfort": {"comfort_power_save": "on"},
                        "prevent_super_cool": {"prevent_super_cool": "on"}
                    },
                    "swing_modes": {
                        "off": {"wind_swing_lr": "off", "wind_swing_ud": "off"},
                        "both": {"wind_swing_lr": "on", "wind_swing_ud": "on"},
                        "horizontal": {"wind_swing_lr": "on", "wind_swing_ud": "off"},
                        "vertical": {"wind_swing_lr": "off", "wind_swing_ud": "on"},
                    },
                    "fan_modes": {
                        "1": {"wind_speed": 1},
                        "20": {"wind_speed": 20},
                        "40": {"wind_speed": 40},
                        "60": {"wind_speed": 60},
                        "80": {"wind_speed": 80},
                        "100": {"wind_speed": 100},
                        "102": {"wind_speed": 102}
                    },
                    "target_temperature": ["temperature", "small_temperature"],
                    "current_temperature": "indoor_temperature",
                    "current_humidity": "indoor_humidity",
                    "pre_mode": "mode",
                    "aux_heat": "ptc",
                    "min_temp": 16,
                    "max_temp": 30,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_HALVES,
                }
            },
            Platform.FAN: {
                "air_speed": {
                    "power": "power",
                    "speeds": list({"wind_speed": value + 1} for value in range(0, 100)),
                    "strict_preset": True,
                    "preset_modes": {
                        "1%": {"wind_speed": 1},
                        "20%": {"wind_speed": 20},
                        "40%": {"wind_speed": 40},
                        "60%": {"wind_speed": 60},
                        "80%": {"wind_speed": 80},
                        "100%": {"wind_speed": 100},
                        "auto": {"wind_speed": 102}
                    }
                },
                "fresh_air_fan": {
                    "power": "fresh_air",
                    "speeds": list({"fresh_air": "on", "fresh_air_fan_speed": value + 1} for value in range(0, 100)),
                    "preset_modes": {
                        "low": {"fresh_air": "on", "fresh_air_fan_speed": 40},
                        "mid": {"fresh_air": "on", "fresh_air_fan_speed": 60},
                        "high": {"fresh_air": "on", "fresh_air_fan_speed": 80},
                        "strong": {"fresh_air": "on", "fresh_air_fan_speed": 100}
                    }
                }
            },
            Platform.TIME: {
                "power_on_timer": {
                    "target_keys": {
                        "duration": "power_on_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_on_timer": "on"}
                },
                "power_off_timer": {
                    "target_keys": {
                        "duration": "power_off_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_off_timer": "on"}
                }
            },
            Platform.BUTTON: {
                "fresh_filter_reset": {
                    "command": {"fresh_filter_reset": 1}
                },
                "cancel_power_on_off_timer": {
                    "command": {"power_on_timer": "off", "power_off_timer": "off"}
                }
            },
            Platform.SWITCH: {
                "buzzer": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "default_value": "on",
                },
                "screen_display": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "display_on_off"
                },
                "prevent_straight_wind": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [1, 2]
                },
                "dry": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "ac_dry"
                },
                "ptc": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "self_clean": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.SELECT: {
                "wind_swing_ud_angle": {
                    "options": {
                        "off": {"wind_swing_ud_angle": 0},
                        "top": {"wind_swing_ud_angle": 1},
                        "upper": {"wind_swing_ud_angle": 25},
                        "middle": {"wind_swing_ud_angle": 50},
                        "lower": {"wind_swing_ud_angle": 75},
                        "bottom": {"wind_swing_ud_angle": 100}
                    }
                },
                "wind_swing_lr_angle": {
                    "options": {
                        "off": {"wind_swing_lr_angle": 0},
                        "leftmost": {"wind_swing_lr_angle": 1},
                        "left": {"wind_swing_lr_angle": 25},
                        "middle": {"wind_swing_lr_angle": 50},
                        "right": {"wind_swing_lr_angle": 75},
                        "rightmost": {"wind_swing_lr_angle": 100}
                    }
                },
                "no_wind_sense": {
                    "options": {
                        "off": {"no_wind_sense": 0},
                        "up_down_no_wind": {"no_wind_sense": 1},
                        "up_no_wind": {"no_wind_sense": 2},
                        "down_no_wind": {"no_wind_sense": 3},
                    }
                }
            },
            Platform.BINARY_SENSOR: {
                "water_pump_running": {
                    "device_class": BinarySensorDeviceClass.RUNNING
                }
            },
            Platform.SENSOR: {
                "mode": {
                    "device_class": SensorDeviceClass.ENUM,
                },
                "indoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_humidity": {
                    "device_class": SensorDeviceClass.HUMIDITY,
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
               "fresh_filter_time_use": {
                    "state_class": SensorStateClass.MEASUREMENT,
                    "unit_of_measurement": UnitOfTime.HOURS
                },
                "current_time_power": {
                    "device_class": SensorDeviceClass.POWER,
                    "unit_of_measurement": UnitOfPower.KILO_WATT,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "suggested_display_precision": 1
                },
                "total_power_consumption": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": UnitOfEnergy.KILO_WATT_HOUR,
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 2,
                    "translation_key": "total_elec_value"
                },
                "compressor_frequency": {
                    "device_class": SensorDeviceClass.FREQUENCY,
                    "unit_of_measurement": UnitOfFrequency.HERTZ,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "target_compressor_frequency": {
                    "device_class": SensorDeviceClass.FREQUENCY,
                    "unit_of_measurement": UnitOfFrequency.HERTZ,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_current": {
                    "device_class": SensorDeviceClass.CURRENT,
                    "unit_of_measurement": UnitOfElectricCurrent.AMPERE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_voltage": {
                    "device_class": SensorDeviceClass.VOLTAGE,
                    "unit_of_measurement": UnitOfElectricPotential.VOLT,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "t2_temp": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "condenser_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "discharge_pipe_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_fan_speed": {
                    "unit_of_measurement": "RPM",
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "target_indoor_fan_speed": {
                    "unit_of_measurement": "RPM",
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_power": {
                    "device_class": SensorDeviceClass.POWER,
                    "unit_of_measurement": UnitOfPower.WATT,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    ("22013201", "22013129"): {
        "rationale": ["off", "on"],
        "initial_query": [
            {},
            {"prevent_straight_wind"},
            {"prevent_super_cool"},
            {"wind_swing_lr_angle"},
            {"wind_swing_ud_angle"},
            {"temperature"},
            {"group_data_one"},
            {"group_data_four"},
            {"group_data_five"},
            {"group_data_one"},
            {"group_data_two"},
            {"group_data_seven"}
        ],
        "polling_query": [
            {"temperature"},
            {"group_data_one"},
            {"group_data_four"},
            {"group_data_five"},
            {"group_data_one"},
            {"group_data_two"},
            {"group_data_seven"}
        ],
        "centralized": ["buzzer_all"],
        "entities": {
            Platform.CLIMATE: {
                "air_conditioner": {
                    "power": "power",
                    "hvac_modes": {
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"}
                    },
                    "preset_modes": {
                        "none": {
                            "cool_power_saving": 0,
                            "prevent_super_cool": "off"
                        },
                        "eco": {"cool_power_saving": 1},
                        "prevent_super_cool": {"prevent_super_cool": "on"}
                    },
                    "swing_modes": {
                        "off": {"wind_swing_lr": "off", "wind_swing_ud": "off"},
                        "both": {"wind_swing_lr": "on", "wind_swing_ud": "on"},
                        "horizontal": {"wind_swing_lr": "on", "wind_swing_ud": "off"},
                        "vertical": {"wind_swing_lr": "off", "wind_swing_ud": "on"},
                    },
                    "fan_modes": {
                        "1": {"wind_speed": 1},
                        "20": {"wind_speed": 20},
                        "40": {"wind_speed": 40},
                        "60": {"wind_speed": 60},
                        "80": {"wind_speed": 80},
                        "100": {"wind_speed": 100},
                        "102": {"wind_speed": 102}
                    },
                    "target_temperature": ["temperature", "small_temperature"],
                    "current_temperature": "indoor_temperature",
                    "current_humidity": "indoor_humidity",
                    "pre_mode": "mode",
                    "aux_heat": "ptc",
                    "min_temp": 16,
                    "max_temp": 30,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_HALVES,
                }
            },
            Platform.FAN: {
                "air_speed": {
                    "power": "power",
                    "speeds": list({"wind_speed": value + 1} for value in range(0, 100)),
                    "strict_preset": True,
                    "preset_modes": {
                        "1%": {"wind_speed": 1},
                        "20%": {"wind_speed": 20},
                        "40%": {"wind_speed": 40},
                        "60%": {"wind_speed": 60},
                        "80%": {"wind_speed": 80},
                        "100%": {"wind_speed": 100},
                        "auto": {"wind_speed": 102}
                    }
                }
            },
            Platform.TIME: {
                "power_on_timer": {
                    "target_keys": {
                        "duration": "power_on_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_on_timer": "on"}
                },
                "power_off_timer": {
                    "target_keys": {
                        "duration": "power_off_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_off_timer": "on"}
                }
            },
            Platform.BUTTON: {
                "cancel_power_on_off_timer": {
                    "command": {"power_on_timer": "off", "power_off_timer": "off"}
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "buzzer_all": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                    "default_value": 1,
                    "translation_key": "buzzer"
                },
                "screen_display": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 100],
                    "translation_key": "display_on_off"
                },
                "dry": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "ac_dry"
                },
                "light_sensitive": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 3]
                },
                "power_saving": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "self_clean": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.SELECT: {
                "wind_swing_ud_angle": {
                    "options": {
                        "off": {"wind_swing_ud_angle": 0},
                        "top": {"wind_swing_ud_angle": 1},
                        "upper": {"wind_swing_ud_angle": 25},
                        "middle": {"wind_swing_ud_angle": 50},
                        "lower": {"wind_swing_ud_angle": 75},
                        "bottom": {"wind_swing_ud_angle": 100}
                    }
                },
                "wind_swing_lr_angle": {
                    "options": {
                        "off": {"wind_swing_lr_angle": 0},
                        "leftmost": {"wind_swing_lr_angle": 1},
                        "left": {"wind_swing_lr_angle": 25},
                        "middle": {"wind_swing_lr_angle": 50},
                        "right": {"wind_swing_lr_angle": 75},
                        "rightmost": {"wind_swing_lr_angle": 100}
                    }
                },
                "wind_around": {
                    "options": {
                        "off": {"wind_around": "off"},
                        "up": {"wind_around": "on", "wind_around_ud": 1},
                        "down": {"wind_around": "on", "wind_around_ud": 2}
                    }
                },
                "prevent_straight_wind": {
                    "options": {
                        "off": {"prevent_straight_wind": 1},
                        "up": {"prevent_straight_wind": 2, "prevent_straight_wind_lr": 2},
                        "down": {"prevent_straight_wind": 2, "prevent_straight_wind_lr": 3}
                    }
                },
                "ptc": {
                    "options": {
                        "off": {"ptc": "off"},
                        "mode_1": {"ptc": "on", "ptc_default_rule": 1},
                        "mode_2": {"ptc": "on", "ptc_default_rule": 0}
                    }
                },
            },
            Platform.BINARY_SENSOR: {
                "water_pump_running": {
                    "device_class": BinarySensorDeviceClass.RUNNING
                }
            },
            Platform.SENSOR: {
                "mode": {
                    "device_class": SensorDeviceClass.ENUM,
                },
                "indoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "outdoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_humidity": {
                    "device_class": SensorDeviceClass.HUMIDITY,
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "current_time_power": {
                    "device_class": SensorDeviceClass.POWER,
                    "unit_of_measurement": UnitOfPower.KILO_WATT,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "suggested_display_precision": 1
                },
                "total_power_consumption": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": UnitOfEnergy.KILO_WATT_HOUR,
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 1,
                    "translation_key": "total_elec_value"
                },
                "compressor_frequency": {
                    "device_class": SensorDeviceClass.FREQUENCY,
                    "unit_of_measurement": UnitOfFrequency.HERTZ,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "target_compressor_frequency": {
                    "device_class": SensorDeviceClass.FREQUENCY,
                    "unit_of_measurement": UnitOfFrequency.HERTZ,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_current": {
                    "device_class": SensorDeviceClass.CURRENT,
                    "unit_of_measurement": UnitOfElectricCurrent.AMPERE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_voltage": {
                    "device_class": SensorDeviceClass.VOLTAGE,
                    "unit_of_measurement": UnitOfElectricPotential.VOLT,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "t2_temp": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "condenser_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "discharge_pipe_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_fan_speed": {
                    "unit_of_measurement": "RPM",
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "target_indoor_fan_speed": {
                    "unit_of_measurement": "RPM",
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_power": {
                    "device_class": SensorDeviceClass.POWER,
                    "unit_of_measurement": UnitOfPower.WATT,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    ("22040055", "22040023", "22040053", "22040057"): {
        "rationale": ["off", "on"],
        "initial_query": [
            {},
            {"prevent_straight_wind"},
            {"prevent_super_cool"},
            {"wind_swing_lr_angle"},
            {"wind_swing_ud_angle"},
            {"group_data_four"},
            {"group_data_five"},
            {"group_data_one"},
            {"group_data_two"},
            {"group_data_seven"}
        ],
        "polling_query": [
            {"indoor_temperature"},
            {"group_data_four"},
            {"group_data_five"},
            {"group_data_one"},
            {"group_data_two"},
            {"group_data_seven"}
        ],
        "centralized": ["buzzer"],
        "calculate":{
            "get": [
                {
                    "lvalue": "[screen_display]",
                    "rvalue": "[screen_display_now]"
                },
            ],
            "set": []
        },
        "entities": {
            Platform.CLIMATE: {
                "air_conditioner": {
                    "power": "power",
                    "hvac_modes": {
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"}
                    },
                    "preset_modes": {
                        "none": {
                            "eco": "off",
                            "comfort_power_save": "off",
                            "prevent_super_cool": "off"
                        },
                        "eco": {"eco": "on"},
                        "comfort": {"comfort_power_save": "on"},
                        "prevent_super_cool": {"prevent_super_cool": "on"}
                    },
                    "swing_modes": {
                        "off": {"wind_swing_lr": "off", "wind_swing_ud": "off"},
                        "both": {"wind_swing_lr": "on", "wind_swing_ud": "on"},
                        "horizontal": {"wind_swing_lr": "on", "wind_swing_ud": "off"},
                        "vertical": {"wind_swing_lr": "off", "wind_swing_ud": "on"},
                    },
                    "fan_modes": {
                        "1": {"wind_speed": 1},
                        "20": {"wind_speed": 20},
                        "40": {"wind_speed": 40},
                        "60": {"wind_speed": 60},
                        "80": {"wind_speed": 80},
                        "100": {"wind_speed": 100},
                        "102": {"wind_speed": 102}
                    },
                    "target_temperature": ["temperature", "small_temperature"],
                    "current_temperature": "indoor_temperature",
                    "current_humidity": "indoor_humidity",
                    "pre_mode": "mode",
                    "aux_heat": "ptc",
                    "min_temp": 16,
                    "max_temp": 30,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_HALVES
                }
            },
            Platform.FAN: {
                "air_speed": {
                    "power": "power",
                    "speeds": list({"wind_speed": value + 1} for value in range(0, 100)),
                    "strict_preset": True,
                    "preset_modes": {
                        "1%": {"wind_speed": 1},
                        "20%": {"wind_speed": 20},
                        "40%": {"wind_speed": 40},
                        "60%": {"wind_speed": 60},
                        "80%": {"wind_speed": 80},
                        "100%": {"wind_speed": 100},
                        "auto": {"wind_speed": 102}
                    }
                }
            },
            Platform.TIME: {
                "power_on_timer": {
                    "target_keys": {
                        "duration": "power_on_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_on_timer": "on"}
                },
                "power_off_timer": {
                    "target_keys": {
                        "duration": "power_off_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_off_timer": "on"}
                }
            },
            Platform.BUTTON: {
                "cancel_power_on_off_timer": {
                    "command": {"power_on_timer": "off", "power_off_timer": "off"}
                }
            },
            Platform.SWITCH: {
                "buzzer": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "default_value": "on",
                },
                "screen_display": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "display_on_off"
                },
                "prevent_straight_wind": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [1, 2]
                },
                "dry": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "ac_dry"
                },
                "ptc": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "self_clean": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.SELECT: {
                "wind_swing_ud_angle": {
                    "options": {
                        "off": {"wind_swing_ud_angle": 0},
                        "top": {"wind_swing_ud_angle": 1},
                        "upper": {"wind_swing_ud_angle": 25},
                        "middle": {"wind_swing_ud_angle": 50},
                        "lower": {"wind_swing_ud_angle": 75},
                        "bottom": {"wind_swing_ud_angle": 100}
                    }
                },
                "wind_swing_lr_angle": {
                    "options": {
                        "off": {"wind_swing_lr_angle": 0},
                        "leftmost": {"wind_swing_lr_angle": 1},
                        "left": {"wind_swing_lr_angle": 25},
                        "middle": {"wind_swing_lr_angle": 50},
                        "right": {"wind_swing_lr_angle": 75},
                        "rightmost": {"wind_swing_lr_angle": 100}
                    }
                }
            },
            Platform.BINARY_SENSOR: {
                "water_pump_running": {
                    "device_class": BinarySensorDeviceClass.RUNNING
                }
            },
            Platform.SENSOR: {
                "mode": {
                    "device_class": SensorDeviceClass.ENUM,
                },
                "indoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "outdoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_humidity": {
                    "device_class": SensorDeviceClass.HUMIDITY,
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "current_time_power": {
                    "device_class": SensorDeviceClass.POWER,
                    "unit_of_measurement": UnitOfPower.KILO_WATT,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "suggested_display_precision": 1
                },
                "total_power_consumption": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": UnitOfEnergy.KILO_WATT_HOUR,
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 2,
                    "translation_key": "total_elec_value"
                },
                "compressor_frequency": {
                    "device_class": SensorDeviceClass.FREQUENCY,
                    "unit_of_measurement": UnitOfFrequency.HERTZ,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "target_compressor_frequency": {
                    "device_class": SensorDeviceClass.FREQUENCY,
                    "unit_of_measurement": UnitOfFrequency.HERTZ,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_current": {
                    "device_class": SensorDeviceClass.CURRENT,
                    "unit_of_measurement": UnitOfElectricCurrent.AMPERE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_voltage": {
                    "device_class": SensorDeviceClass.VOLTAGE,
                    "unit_of_measurement": UnitOfElectricPotential.VOLT,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "t2_temp": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "condenser_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "discharge_pipe_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_fan_speed": {
                    "unit_of_measurement": "RPM",
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "target_indoor_fan_speed": {
                    "unit_of_measurement": "RPM",
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "compressor_power": {
                    "device_class": SensorDeviceClass.POWER,
                    "unit_of_measurement": UnitOfPower.WATT,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    "default_central_air_conditioner": {
        "rationale": ["off", "on"],
        "initial_query": [
            {},
            {"indoor_temperature"},
            {"out_run_status"},
            {"prevent_super_cool"},
            {"run_status"}
        ],
        "polling_query": [
            {"indoor_temperature"},
            {"out_run_status"}
        ],
        "calculate": {
            "get": [
                {
                    "lvalue": "[total_elec_value]",
                    "rvalue": "float([total_elec]) / 100"
                },
            ],
        },
        "entities": {
            Platform.CLIMATE: {
                "air_conditioner": {
                    "power": "power",
                    "hvac_modes": {
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"}
                    },
                    "preset_modes": {
                        "none": {
                            "eco": "off",
                            "cool_power_saving": 0,
                            "strong_wind": "off",
                            "prevent_super_cool": "off"
                        },
                        "eco": {
                            "eco": "on",
                            "cool_power_saving": 1
                        },
                        "boost": {
                            "strong_wind": "on",
                            "prevent_super_cool": "off"
                        },
                        "prevent_super_cool": {"prevent_super_cool": "on"}
                    },
                    "fan_modes": {
                        "1": {"wind_speed": 1},
                        "20": {"wind_speed": 20},
                        "40": {"wind_speed": 40},
                        "60": {"wind_speed": 60},
                        "80": {"wind_speed": 80},
                        "100": {"wind_speed": 100},
                        "102": {"wind_speed": 102}
                    },
                    "target_temperature": ["temperature", "small_temperature"],
                    "current_temperature": "indoor_temperature",
                    "pre_mode": "mode",
                    "aux_heat": "ptc",
                    "min_temp": 16,
                    "max_temp": 30,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_HALVES,
                }
            },
            Platform.FAN: {
                "air_speed": {
                    "power": "power",
                    "speeds": list({"wind_speed": value + 1} for value in range(0, 100)),
                    "strict_preset": True,
                    "preset_modes": {
                        "1%": {"wind_speed": 1},
                        "20%": {"wind_speed": 20},
                        "40%": {"wind_speed": 40},
                        "60%": {"wind_speed": 60},
                        "80%": {"wind_speed": 80},
                        "100%": {"wind_speed": 100},
                        "auto": {"wind_speed": 102}
                    }
                }
            },
            Platform.TIME: {
                "power_on_timer": {
                    "target_keys": {
                        "duration": "power_on_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_on_timer": "on"}
                },
                "power_off_timer": {
                    "target_keys": {
                        "duration": "power_off_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_off_timer": "on"}
                }
            },
            Platform.BUTTON: {
                "cancel_power_on_off_timer": {
                    "command": {"power_on_timer": "off", "power_off_timer": "off"}
                }
            },
            Platform.SWITCH: {
                "fengguan_remove_odor": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["on", "off"],
                },
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "ptc": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "follow_body_sense": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["off", "on"],
                    "command": {"follow_body_sense_enable": 1}
                },
                "self_clean": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.SENSOR: {
                "mode": {
                    "device_class": SensorDeviceClass.ENUM,
                },
                "indoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "outdoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "total_elec_value": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": "kWh",
                    "state_class": SensorStateClass.TOTAL_INCREASING
                }
            }
        }
    },
    ("22396505", "22396521", "22396525", "22396533"): {
        "rationale": ["off", "on"],
        "initial_query": [
            {},
            {"indoor_temperature"},
            {"indoor_humidity"},
            {"prevent_super_cool"},
            {"run_status"}
        ],
        "polling_query": [
            {"indoor_temperature"}
        ],
        "entities": {
            Platform.CLIMATE: {
                "air_conditioner": {
                    "power": "power",
                    "hvac_modes": {
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"}
                    },
                    "preset_modes": {
                        "none": {
                            "strong_wind": "off",
                            "prevent_super_cool": 0
                        },
                        "boost": {
                            "strong_wind": "on",
                            "prevent_super_cool": 0
                        },
                        "prevent_super_cool": {"prevent_super_cool": 1}
                    },
                    "fan_modes": {
                        "1": {"wind_speed": 1},
                        "20": {"wind_speed": 20},
                        "40": {"wind_speed": 40},
                        "60": {"wind_speed": 60},
                        "80": {"wind_speed": 80},
                        "100": {"wind_speed": 100},
                        "102": {"wind_speed": 102}
                    },
                    "target_temperature": ["temperature", "small_temperature"],
                    "current_temperature": "indoor_temperature",
                    "current_humidity": "indoor_humidity",
                    "pre_mode": "mode",
                    "aux_heat": "ptc",
                    "min_temp": 16,
                    "max_temp": 30,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_HALVES,
                }
            },
            Platform.FAN: {
                "air_speed": {
                    "power": "power",
                    "speeds": list({"wind_speed": value + 1} for value in range(0, 100)),
                    "strict_preset": True,
                    "preset_modes": {
                        "1%": {"wind_speed": 1},
                        "20%": {"wind_speed": 20},
                        "40%": {"wind_speed": 40},
                        "60%": {"wind_speed": 60},
                        "80%": {"wind_speed": 80},
                        "100%": {"wind_speed": 100},
                        "auto": {"wind_speed": 102}
                    }
                }
            },
            Platform.TIME: {
                "power_on_timer": {
                    "target_keys": {
                        "duration": "power_on_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_on_timer": "on"}
                },
                "power_off_timer": {
                    "target_keys": {
                        "duration": "power_off_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_off_timer": "on"}
                }
            },
            Platform.BUTTON: {
                "cancel_power_on_off_timer": {
                    "command": {"power_on_timer": "off", "power_off_timer": "off"}
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "dry": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "ac_dry"
                },
                "follow_body_sense": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["off", "on"],
                    "command": {"follow_body_sense_enable": 1}
                },
                "self_clean": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.SENSOR: {
                "mode": {
                    "device_class": SensorDeviceClass.ENUM,
                },
                "indoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_humidity": {
                    "device_class": SensorDeviceClass.HUMIDITY,
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "cur_humidity"
                },
                "outdoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    "22396517": {
        "rationale": ["off", "on"],
        "initial_query": [
            {},
            {"indoor_temperature"},
            {"indoor_humidity"},
            {"no_wind_sense"},
            {"prevent_super_cool"},
            {"run_status"}
        ],
        "polling_query": [
            {"indoor_temperature"}
        ],
        "entities": {
            Platform.CLIMATE: {
                "air_conditioner": {
                    "power": "power",
                    "hvac_modes": {
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"}
                    },
                    "preset_modes": {
                        "none": {
                            "strong_wind": "off",
                            "prevent_super_cool": 0
                        },
                        "boost": {
                            "strong_wind": "on",
                            "prevent_super_cool": 0
                        },
                        "prevent_super_cool": {"prevent_super_cool": 1}
                    },
                    "fan_modes": {
                        "1": {"wind_speed": 1},
                        "20": {"wind_speed": 20},
                        "40": {"wind_speed": 40},
                        "60": {"wind_speed": 60},
                        "80": {"wind_speed": 80},
                        "100": {"wind_speed": 100},
                        "102": {"wind_speed": 102}
                    },
                    "target_temperature": ["temperature", "small_temperature"],
                    "current_temperature": "indoor_temperature",
                    "current_humidity": "indoor_humidity",
                    "pre_mode": "mode",
                    "aux_heat": "ptc",
                    "min_temp": 16,
                    "max_temp": 30,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_HALVES,
                }
            },
            Platform.FAN: {
                "air_speed": {
                    "power": "power",
                    "speeds": list({"wind_speed": value + 1} for value in range(0, 100)),
                    "strict_preset": True,
                    "preset_modes": {
                        "1%": {"wind_speed": 1},
                        "20%": {"wind_speed": 20},
                        "40%": {"wind_speed": 40},
                        "60%": {"wind_speed": 60},
                        "80%": {"wind_speed": 80},
                        "100%": {"wind_speed": 100},
                        "auto": {"wind_speed": 102}
                    }
                }
            },
            Platform.TIME: {
                "power_on_timer": {
                    "target_keys": {
                        "duration": "power_on_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_on_timer": "on"}
                },
                "power_off_timer": {
                    "target_keys": {
                        "duration": "power_off_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_off_timer": "on"}
                }
            },
            Platform.BUTTON: {
                "cancel_power_on_off_timer": {
                    "command": {"power_on_timer": "off", "power_off_timer": "off"}
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "dry": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "ac_dry"
                },
                "no_wind_sense": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "follow_body_sense": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["off", "on"],
                    "command": {"follow_body_sense_enable": 1}
                },
                "self_clean": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.SELECT: {
                "up_down_wind_direction": {
                    "options": {
                        "auto": {"up_down_wind_direction": 0, "wind_swing_ud": "on"},
                        "top": {"up_down_wind_direction": 1, "wind_swing_ud": "off"},
                        "upper": {"up_down_wind_direction": 3, "wind_swing_ud": "off"},
                        "middle": {"up_down_wind_direction": 5, "wind_swing_ud": "off"},
                        "lower": {"up_down_wind_direction": 7, "wind_swing_ud": "off"},
                        "bottom": {"up_down_wind_direction": 9, "wind_swing_ud": "off"}
                    },
                    "translation_key": "wind_swing_ud_angle"
                },
                "left_right_wind_direction": {
                    "options": {
                        "auto": {"left_right_wind_direction": 0, "wind_swing_lr": "on"},
                        "leftmost": {"left_right_wind_direction": 1, "wind_swing_lr": "off"},
                        "left": {"left_right_wind_direction": 3, "wind_swing_lr": "off"},
                        "middle": {"left_right_wind_direction": 5, "wind_swing_lr": "off"},
                        "right": {"left_right_wind_direction": 7, "wind_swing_lr": "off"},
                        "rightmost": {"left_right_wind_direction": 9, "wind_swing_lr": "off"}
                    },
                    "translation_key": "wind_swing_lr_angle"
                }
            },
            Platform.SENSOR: {
                "mode": {
                    "device_class": SensorDeviceClass.ENUM,
                },
                "indoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_humidity": {
                    "device_class": SensorDeviceClass.HUMIDITY,
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "cur_humidity"
                },
                "outdoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    "23096245": {
        "rationale": ["off", "on"],
        "initial_query": [
            {},
            {"run_status"},
            {"out_run_status"}
        ],
        "polling_query": [
            {"out_run_status"}
        ],
        "entities": {
            Platform.CLIMATE: {
                "air_conditioner": {
                    "power": "power",
                    "hvac_modes": {
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"}
                    },
                    "fan_modes": {
                        "1": {"wind_speed": 1},
                        "20": {"wind_speed": 20},
                        "40": {"wind_speed": 40},
                        "60": {"wind_speed": 60},
                        "80": {"wind_speed": 80},
                        "100": {"wind_speed": 100},
                        "102": {"wind_speed": 102}
                    },
                    "target_temperature": ["temperature"],
                    "current_temperature": "indoor_temperature",
                    "pre_mode": "mode",
                    "aux_heat": "ptc",
                    "min_temp": 16,
                    "max_temp": 30,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE,
                }
            },
            Platform.FAN: {
                "air_speed": {
                    "power": "power",
                    "speeds": list({"wind_speed": value + 1} for value in range(0, 100)),
                    "strict_preset": True,
                    "preset_modes": {
                        "1%": {"wind_speed": 1},
                        "20%": {"wind_speed": 20},
                        "40%": {"wind_speed": 40},
                        "60%": {"wind_speed": 60},
                        "80%": {"wind_speed": 80},
                        "100%": {"wind_speed": 100},
                        "auto": {"wind_speed": 102}
                    }
                }
            },
            Platform.TIME: {
                "power_on_timer": {
                    "target_keys": {
                        "duration": "power_on_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_on_timer": "on"}
                },
                "power_off_timer": {
                    "target_keys": {
                        "duration": "power_off_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_off_timer": "on"}
                }
            },
            Platform.BUTTON: {
                "cancel_power_on_off_timer": {
                    "command": {"power_on_timer": "off", "power_off_timer": "off"}
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "ptc": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "self_clean": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.SENSOR: {
                "mode": {
                    "device_class": SensorDeviceClass.ENUM,
                },
                "indoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "outdoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    ("22396337", "22396345", "22396335", "22396339", "22396341"): {
        "rationale": ["off", "on"],
        "initial_query": [
            {},
            {"run_status"},
            {"out_run_status"}
        ],
        "polling_query": [
            {"out_run_status"}
        ],
        "entities": {
            Platform.CLIMATE: {
                "air_conditioner": {
                    "power": "power",
                    "hvac_modes": {
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"}
                    },
                    "fan_modes": {
                        "1": {"wind_speed": 1},
                        "20": {"wind_speed": 20},
                        "40": {"wind_speed": 40},
                        "60": {"wind_speed": 60},
                        "80": {"wind_speed": 80},
                        "100": {"wind_speed": 100},
                        "102": {"wind_speed": 102}
                    },
                    "target_temperature": ["temperature", "small_temperature"],
                    "current_temperature": "indoor_temperature",
                    "current_humidity": "indoor_humidity",
                    "pre_mode": "mode",
                    "aux_heat": "ptc",
                    "min_temp": 16,
                    "max_temp": 30,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_HALVES,
                }
            },
            Platform.FAN: {
                "air_speed": {
                    "power": "power",
                    "speeds": list({"wind_speed": value + 1} for value in range(0, 100)),
                    "strict_preset": True,
                    "preset_modes": {
                        "1%": {"wind_speed": 1},
                        "20%": {"wind_speed": 20},
                        "40%": {"wind_speed": 40},
                        "60%": {"wind_speed": 60},
                        "80%": {"wind_speed": 80},
                        "100%": {"wind_speed": 100},
                        "auto": {"wind_speed": 102}
                    }
                }
            },
            Platform.TIME: {
                "power_on_timer": {
                    "target_keys": {
                        "duration": "power_on_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_on_timer": "on"}
                },
                "power_off_timer": {
                    "target_keys": {
                        "duration": "power_off_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_off_timer": "on"}
                }
            },
            Platform.BUTTON: {
                "cancel_power_on_off_timer": {
                    "command": {"power_on_timer": "off", "power_off_timer": "off"}
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "ptc": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "self_clean": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.SENSOR: {
                "mode": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "indoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_humidity": {
                    "device_class": SensorDeviceClass.HUMIDITY,
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "cur_humidity"
                },
                "outdoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    "23096653": {
        "rationale": ["off", "on"],
        "initial_query": [
            {},
            {"indoor_temperature"},
            {"out_run_status"},
            {"run_status"}
        ],
        "polling_query": [
            {"indoor_temperature"},
            {"out_run_status"}
        ],
        "calculate": {
            "get": [
                {
                    "lvalue": "[total_elec_value]",
                    "rvalue": "float([total_elec]) / 100"
                },
            ],
        },
        "entities": {
            Platform.CLIMATE: {
                "air_conditioner": {
                    "power": "power",
                    "hvac_modes": {
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"}
                    },
                    "preset_modes": {
                        "none": {
                            "eco": 0,
                            "strong_wind": "off"
                        },
                        "eco": {"eco": 1},
                        "boost": {"strong_wind": "on"}
                    },
                    "fan_modes": {
                        "1": {"wind_speed": 1},
                        "20": {"wind_speed": 20},
                        "40": {"wind_speed": 40},
                        "60": {"wind_speed": 60},
                        "80": {"wind_speed": 80},
                        "100": {"wind_speed": 100},
                        "102": {"wind_speed": 102}
                    },
                    "target_temperature": ["temperature", "small_temperature"],
                    "current_temperature": "indoor_temperature",
                    "pre_mode": "mode",
                    "aux_heat": "ptc",
                    "min_temp": 16,
                    "max_temp": 30,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_HALVES,
                }
            },
            Platform.FAN: {
                "air_speed": {
                    "power": "power",
                    "speeds": list({"wind_speed": value + 1} for value in range(0, 100)),
                    "strict_preset": True,
                    "preset_modes": {
                        "1%": {"wind_speed": 1},
                        "20%": {"wind_speed": 20},
                        "40%": {"wind_speed": 40},
                        "60%": {"wind_speed": 60},
                        "80%": {"wind_speed": 80},
                        "100%": {"wind_speed": 100},
                        "auto": {"wind_speed": 102}
                    }
                }
            },
            Platform.TIME: {
                "power_on_timer": {
                    "target_keys": {
                        "duration": "power_on_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_on_timer": "on"}
                },
                "power_off_timer": {
                    "target_keys": {
                        "duration": "power_off_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_off_timer": "on"}
                }
            },
            Platform.BUTTON: {
                "cancel_power_on_off_timer": {
                    "command": {"power_on_timer": "off", "power_off_timer": "off"}
                }
            },
            Platform.SWITCH: {
                "fengguan_remove_odor": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["on", "off"],
                },
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "ptc": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "follow_body_sense": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["off", "on"],
                    "command": {"follow_body_sense_enable": 1}
                },
                "self_clean": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "dry": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "ac_dry"
                }
            },
            Platform.SENSOR: {
                "mode": {
                    "device_class": SensorDeviceClass.ENUM,
                },
                "indoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "outdoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "total_elec_value": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": "kWh",
                    "state_class": SensorStateClass.TOTAL_INCREASING
                }
            }
        }
    },
    ("22396399", "22396403", "22396405"): {
        "rationale": ["off", "on"],
        "initial_query": [
            {},
            {"indoor_temperature"},
            {"outdoor_temperature"},
            {"prevent_super_cool"},
            {"run_status"}
        ],
        "polling_query": [
            {"indoor_temperature"}
        ],
        "entities": {
            Platform.CLIMATE: {
                "air_conditioner": {
                    "power": "power",
                    "hvac_modes": {
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"}
                    },
                    "preset_modes": {
                        "none": {
                            "strong_wind": "off",
                            "prevent_super_cool": 0
                        },
                        "boost": {
                            "strong_wind": "on",
                            "prevent_super_cool": 0
                        },
                        "prevent_super_cool": {"prevent_super_cool": 1}
                    },
                    "fan_modes": {
                        "1": {"wind_speed": 1},
                        "20": {"wind_speed": 20},
                        "40": {"wind_speed": 40},
                        "60": {"wind_speed": 60},
                        "80": {"wind_speed": 80},
                        "100": {"wind_speed": 100},
                        "102": {"wind_speed": 102}
                    },
                    "target_temperature": ["temperature", "small_temperature"],
                    "current_temperature": "indoor_temperature",
                    "pre_mode": "mode",
                    "aux_heat": "ptc",
                    "min_temp": 16,
                    "max_temp": 30,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_HALVES,
                }
            },
            Platform.FAN: {
                "air_speed": {
                    "power": "power",
                    "speeds": list({"wind_speed": value + 1} for value in range(0, 100)),
                    "strict_preset": True,
                    "preset_modes": {
                        "1%": {"wind_speed": 1},
                        "20%": {"wind_speed": 20},
                        "40%": {"wind_speed": 40},
                        "60%": {"wind_speed": 60},
                        "80%": {"wind_speed": 80},
                        "100%": {"wind_speed": 100},
                        "auto": {"wind_speed": 102}
                    }
                }
            },
            Platform.TIME: {
                "power_on_timer": {
                    "target_keys": {
                        "duration": "power_on_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_on_timer": "on"}
                },
                "power_off_timer": {
                    "target_keys": {
                        "duration": "power_off_time_value"
                    },
                    "time_mode": "convert",
                    "command": {"power_off_timer": "on"}
                }
            },
            Platform.BUTTON: {
                "cancel_power_on_off_timer": {
                    "command": {"power_on_timer": "off", "power_off_timer": "off"}
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "ptc": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "dry": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "ac_dry"
                },
                "follow_body_sense": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["off", "on"],
                    "command": {"follow_body_sense_enable": 1}
                },
                "self_clean": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.SENSOR: {
                "mode": {
                    "device_class": SensorDeviceClass.ENUM,
                },
                "indoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "outdoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "outdoor_temperature"
                }
            }
        }
    },
    "default_central_fresh_air": {
        "rationale": ["off", "on"],
        "initial_query": [
            {},
            {"fresh_air_mode"},
            {"fresh_filter_time"},
            {"indoor_temperature"},
            {"new_wind_humidity"},
            {"run_status"},
            {"wind_strength"}
        ],
        "polling_query": [
            {"indoor_temperature"}
        ],
        "entities": {
            Platform.FAN: {
                "fan": {
                    "translation_key": "fresh_air_fan",
                    "power": "new_wind_machine",
                    "speeds": list({"fresh_air_fan_speed": value + 1} for value in range(0, 100)),
                    "preset_modes": {
                        "heat_exchange": {
                            "fresh_air_mode": 1,
                            "exhaust_strength": 0,
                            "wind_strength": 0
                        },
                        "smooth_in": {
                            "fresh_air_mode": 2,
                            "exhaust_strength": 0,
                            "wind_strength": 0
                        },
                        "rough_in": {
                            "fresh_air_mode": 2,
                            "exhaust_strength": 0,
                            "wind_strength": 1
                        },
                        "smooth_out": {
                            "fresh_air_mode": 3,
                            "exhaust_strength": 0,
                            "wind_strength": 0
                        },
                        "rough_out": {
                            "fresh_air_mode": 3,
                            "exhaust_strength": 1,
                            "wind_strength": 0
                        },
                        "auto": {
                            "fresh_air_mode": 4,
                            "exhaust_strength": 0,
                            "wind_strength": 0
                        },
                        "innercycle": {
                            "fresh_air_mode": 5,
                            "exhaust_strength": 0,
                            "wind_strength": 0
                        },
                    }
                }
            },
            Platform.SWITCH: {
                "fresh_air_remove_odor": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                }
            },
            Platform.SENSOR: {
                "fresh_filter_time": {
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "new_wind_humidity": {
                    "device_class": SensorDeviceClass.HUMIDITY,
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    "26093137": {
        "rationale": ["off", "on"],
        "initial_query": [
            {},
            {"degerming"}
        ],
        "polling_query": [
            {"degerming"}
        ],
        "entities": {
            Platform.FAN: {
                "fresh_air_fan": {
                    "power": "fresh_air",
                    "rationale": [0, 3],
                    "speeds": list({"fresh_air": 3, "fresh_air_fan_speed": value + 1} for value in range(0, 100)),
                    "preset_modes": {
                        "heat_exchange": {
                            "fresh_air": 3,
                            "fresh_air_mode": 1
                        },
                        "rough_in": {
                            "fresh_air": 3,
                            "fresh_air_mode": 2
                        },
                        "smooth_in": {
                            "fresh_air": 3,
                            "fresh_air_mode": 3
                        },
                        "rough_out": {
                            "fresh_air": 3,
                            "fresh_air_mode": 4
                        },
                        "smooth_out": {
                            "fresh_air": 3,
                            "fresh_air_mode": 5
                        },
                        "auto": {
                            "fresh_air": 3,
                            "fresh_air_mode": 7
                        }
                    }
                }
            },
            Platform.SWITCH: {
                "degerming": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            }
        }
    },
    "default_central_miniaturized_fresh_air": {
        "rationale": ["off", "on"],
        "initial_query": [
            {},
            {"fresh_air_mode"},
            {"fresh_filter_time"},
            {"indoor_temperature"},
            {"run_status"}
        ],
        "polling_query": [
            {"indoor_temperature"}
        ],
        "entities": {
            Platform.FAN: {
                "intake_fan": {
                    "power": "new_wind_machine_intake_switch",
                    "rationale": [0, 1],
                    "speeds": list({"fresh_air_intake_fan_speed": value + 1} for value in range(0, 100))
                },
                "exhaust_fan": {
                    "power": "new_wind_machine_exhaust_switch",
                    "rationale": [0, 1],
                    "speeds": list({"fresh_air_exhaust_fan_speed": value + 1} for value in range(0, 100))
                }
            },
            Platform.SWITCH: {
                "new_wind_machine": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "power"
                },
                "fresh_air_remove_odor": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1]
                }
            },
            Platform.SELECT: {
                "fresh_air_mode": {
                    "options": {
                        "heat_exchange": {
                            "fresh_air_mode": 1
                        },
                        "strong": {
                            "fresh_air_mode": 7
                        },
                        "vacation": {
                            "fresh_air_mode": 8
                        },
                        "auto": {
                            "fresh_air_mode": 4
                        }
                    }
                }
            },
            Platform.SENSOR: {
                "fresh_filter_time": {
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "indoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "outdoor_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    }
}
