from custom_components.midea_smart_home.device_mapping._common import *

DEVICE_MAPPING = {
    "default": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.CLIMATE: {
                "storage_zone": {
                    "power": "storage_power",
                    "hvac_modes": {
                        "off": {"storage_power": "off"},
                        "cool": {"storage_power": "on"}
                    },
                    "target_temperature": "storage_temperature",
                    "current_temperature": "refrigeration_real_temperature",
                    "min_temp": 2,
                    "max_temp": 8,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                },
                "freezing_zone": {
                    "power": "freezing_power",
                    "hvac_modes": {
                        "off": {"freezing_power": "off"},
                        "cool": {"freezing_power": "on"}
                    },
                    "target_temperature": "freezing_temperature",
                    "current_temperature": "freezing_real_temperature",
                    "min_temp": -24,
                    "max_temp": -16,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                }
            },
            Platform.SWITCH: {
                "storage_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "freezing_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "preservation_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "storage_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "freezing_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "deep_cold_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "open_door_tips_switch": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "intelligent_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "daily"
                },
                "freezing_light_open_chose": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "telstar_saving_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "silent_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                }
            },
            Platform.SELECT: {
                "flexzone_function": {
                    "options": {
                        "zero_degree": {"left_flexzone_temperature": "0", "right_flexzone_temperature": "0"},
                        "treasure": {"left_flexzone_temperature": "3", "right_flexzone_temperature": "3"},
                        "mother_baby": {"left_flexzone_temperature": "4", "right_flexzone_temperature": "4"}
                    }
                },
                "dsp_sterilization_mode": {
                    "options": {
                        "daily_mode": {"electronic_clean_strong": "off"},
                        "strong_mode": {"electronic_clean_strong": "on"}
                    }
                },
                "ice_making_function": {
                    "options": {
                        "off": {"freezing_ice_machine_power": "off", "rapid_ice_making": "off"},
                        "rapid_ice_making": {"freezing_ice_machine_power": "on", "rapid_ice_making": "on"},
                        "normal_ice_making": {"freezing_ice_machine_power": "on", "rapid_ice_making": "off"}
                    }
                },
                "open_door_warning_time": {
                    "options": {
                        "30": {"open_door_warning_time": "3"},
                        "40": {"open_door_warning_time": "4"},
                        "50": {"open_door_warning_time": "5"},
                        "60": {"open_door_warning_time": "6"},
                        "70": {"open_door_warning_time": "7"},
                        "80": {"open_door_warning_time": "8"},
                        "90": {"open_door_warning_time": "9"},
                        "100": {"open_door_warning_time": "10"},
                        "110": {"open_door_warning_time": "11"},
                        "120": {"open_door_warning_time": "12"},
                        "130": {"open_door_warning_time": "13"},
                        "140": {"open_door_warning_time": "14"},
                        "150": {"open_door_warning_time": "15"},
                        "160": {"open_door_warning_time": "16"},
                        "170": {"open_door_warning_time": "17"},
                        "180": {"open_door_warning_time": "18"},
                        "190": {"open_door_warning_time": "19"},
                        "200": {"open_door_warning_time": "20"},
                        "210": {"open_door_warning_time": "21"},
                        "220": {"open_door_warning_time": "22"},
                        "230": {"open_door_warning_time": "23"},
                        "240": {"open_door_warning_time": "24"},
                        "250": {"open_door_warning_time": "25"},
                        "260": {"open_door_warning_time": "26"},
                        "270": {"open_door_warning_time": "27"},
                        "280": {"open_door_warning_time": "28"},
                        "290": {"open_door_warning_time": "29"},
                        "300": {"open_door_warning_time": "30"}
                    }
                },
                "cooling_time_start_hour": {
                    "options": {
                        "20": {"cooling_time_start_hour": "20"},
                        "21": {"cooling_time_start_hour": "21"},
                        "22": {"cooling_time_start_hour": "22"},
                        "23": {"cooling_time_start_hour": "23"}
                    }
                },
                "rise_time_start_hour": {
                    "options": {
                        "5": {"rise_time_start_hour": "5"},
                        "6": {"rise_time_start_hour": "6"},
                        "7": {"rise_time_start_hour": "7"},
                        "8": {"rise_time_start_hour": "8"}
                    }
                }
            },
            Platform.BINARY_SENSOR: {
                "storage_door_state": {
                    "device_class": BinarySensorDeviceClass.DOOR,
                },
                "freezer_door_state": {
                    "device_class": BinarySensorDeviceClass.DOOR,
                },
                "storage_door_open_overtime": {
                    "device_class": BinarySensorDeviceClass.PROBLEM
                },
                "freezer_door_open_overtime": {
                    "device_class": BinarySensorDeviceClass.PROBLEM
                },
                "freezing_all_ice_status": {
                    "device_class": BinarySensorDeviceClass.OCCUPANCY,
                    "rationale": ["invalid", "valid"]
                },
                "freezing_ice_machine_power": {
                    "device_class": BinarySensorDeviceClass.RUNNING,
                    "translation_key": "ice_status"
                }
            },
            Platform.SENSOR: {
                "storage_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "freezing_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "refrigeration_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "freezing_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "left_flexzone_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "flexzone_temperature"
                },
                "left_variable_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "flexzone_real_temperature"
                }
            }
        }
    },
    "default_fridge": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.CLIMATE: {
                "storage_zone": {
                    "power": "storage_power",
                    "hvac_modes": {
                        "off": {"storage_power": "off"},
                        "cool": {"storage_power": "on"}
                    },
                    "target_temperature": "storage_temperature",
                    "current_temperature": "refrigeration_real_temperature",
                    "min_temp": 2,
                    "max_temp": 8,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                },
                "freezing_zone": {
                    "power": "freezing_power",
                    "hvac_modes": {
                        "off": {"freezing_power": "off"},
                        "cool": {"freezing_power": "on"}
                    },
                    "target_temperature": "freezing_temperature",
                    "current_temperature": "freezing_real_temperature",
                    "min_temp": -24,
                    "max_temp": -16,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                }
            },
            Platform.SWITCH: {
                "storage_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "freezing_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "preservation_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "storage_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "freezing_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "deep_cold_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "open_door_tips_switch": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "intelligent_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "daily"
                },
                "freezing_light_open_chose": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "telstar_saving_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "silent_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                }
            },
            Platform.SELECT: {
                "flexzone_function": {
                    "options": {
                        "zero_degree": {"left_flexzone_temperature": "0", "right_flexzone_temperature": "0"},
                        "treasure": {"left_flexzone_temperature": "3", "right_flexzone_temperature": "3"},
                        "mother_baby": {"left_flexzone_temperature": "4", "right_flexzone_temperature": "4"}
                    }
                },
                "dsp_sterilization_mode": {
                    "options": {
                        "daily_mode": {"electronic_clean_strong": "off"},
                        "strong_mode": {"electronic_clean_strong": "on"}
                    }
                },
                "ice_making_function": {
                    "options": {
                        "off": {"freezing_ice_machine_power": "off", "rapid_ice_making": "off"},
                        "rapid_ice_making": {"freezing_ice_machine_power": "on", "rapid_ice_making": "on"},
                        "normal_ice_making": {"freezing_ice_machine_power": "on", "rapid_ice_making": "off"}
                    }
                },
                "open_door_warning_time": {
                    "options": {
                        "30": {"open_door_warning_time": "3"},
                        "40": {"open_door_warning_time": "4"},
                        "50": {"open_door_warning_time": "5"},
                        "60": {"open_door_warning_time": "6"},
                        "70": {"open_door_warning_time": "7"},
                        "80": {"open_door_warning_time": "8"},
                        "90": {"open_door_warning_time": "9"},
                        "100": {"open_door_warning_time": "10"},
                        "110": {"open_door_warning_time": "11"},
                        "120": {"open_door_warning_time": "12"},
                        "130": {"open_door_warning_time": "13"},
                        "140": {"open_door_warning_time": "14"},
                        "150": {"open_door_warning_time": "15"},
                        "160": {"open_door_warning_time": "16"},
                        "170": {"open_door_warning_time": "17"},
                        "180": {"open_door_warning_time": "18"},
                        "190": {"open_door_warning_time": "19"},
                        "200": {"open_door_warning_time": "20"},
                        "210": {"open_door_warning_time": "21"},
                        "220": {"open_door_warning_time": "22"},
                        "230": {"open_door_warning_time": "23"},
                        "240": {"open_door_warning_time": "24"},
                        "250": {"open_door_warning_time": "25"},
                        "260": {"open_door_warning_time": "26"},
                        "270": {"open_door_warning_time": "27"},
                        "280": {"open_door_warning_time": "28"},
                        "290": {"open_door_warning_time": "29"},
                        "300": {"open_door_warning_time": "30"}
                    }
                },
                "cooling_time_start_hour": {
                    "options": {
                        "20": {"cooling_time_start_hour": "20"},
                        "21": {"cooling_time_start_hour": "21"},
                        "22": {"cooling_time_start_hour": "22"},
                        "23": {"cooling_time_start_hour": "23"}
                    }
                },
                "rise_time_start_hour": {
                    "options": {
                        "5": {"rise_time_start_hour": "5"},
                        "6": {"rise_time_start_hour": "6"},
                        "7": {"rise_time_start_hour": "7"},
                        "8": {"rise_time_start_hour": "8"}
                    }
                }
            },
            Platform.BINARY_SENSOR: {
                "storage_door_state": {
                    "device_class": BinarySensorDeviceClass.DOOR,
                },
                "freezer_door_state": {
                    "device_class": BinarySensorDeviceClass.DOOR,
                },
                "storage_door_open_overtime": {
                    "device_class": BinarySensorDeviceClass.PROBLEM
                },
                "freezer_door_open_overtime": {
                    "device_class": BinarySensorDeviceClass.PROBLEM
                },
                "freezing_all_ice_status": {
                    "device_class": BinarySensorDeviceClass.OCCUPANCY,
                    "rationale": ["invalid", "valid"]
                },
                "freezing_ice_machine_power": {
                    "device_class": BinarySensorDeviceClass.RUNNING,
                    "translation_key": "ice_status"
                }
            },
            Platform.SENSOR: {
                "storage_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "freezing_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "refrigeration_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "freezing_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "left_flexzone_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "flexzone_temperature"
                },
                "left_variable_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "flexzone_real_temperature"
                }
            }
        }
    },
    "310A0808": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.CLIMATE: {
                "storage_zone": {
                    "power": "storage_power",
                    "hvac_modes": {
                        "off": {"storage_power": "off"},
                        "cool": {"storage_power": "on"}
                    },
                    "target_temperature": "storage_temperature",
                    "current_temperature": "refrigeration_real_temperature",
                    "min_temp": 2,
                    "max_temp": 8,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                },
                "freezing_zone": {
                    "power": "freezing_power",
                    "hvac_modes": {
                        "off": {"freezing_power": "off"},
                        "cool": {"freezing_power": "on"}
                    },
                    "target_temperature": "freezing_temperature",
                    "current_temperature": "freezing_real_temperature",
                    "min_temp": -24,
                    "max_temp": -16,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                }
            },
            Platform.SWITCH: {
                "storage_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "freezing_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "storage_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "freezing_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "intelligent_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                }
            },
            Platform.BINARY_SENSOR: {
                "storage_door_state": {
                    "device_class": BinarySensorDeviceClass.DOOR,
                },
                "freezer_door_state": {
                    "device_class": BinarySensorDeviceClass.DOOR,
                }
            },
            Platform.SENSOR: {
                "storage_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "freezing_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "refrigeration_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "freezing_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    ("310A1700", "310A2115", "310A2245"): {
        "rationale": ["off", "on"],
        "polling_query": [
            {"temperature"}
        ],
        "entities": {
            Platform.CLIMATE: {
                "storage_zone": {
                    "power": "storage_power",
                    "hvac_modes": {
                        "off": {"storage_power": "off"},
                        "cool": {"storage_power": "on"}
                    },
                    "target_temperature": "storage_temperature",
                    "current_temperature": "refrigeration_real_temperature",
                    "min_temp": 2,
                    "max_temp": 8,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                },
                "freezing_zone": {
                    "power": "freezing_power",
                    "hvac_modes": {
                        "off": {"freezing_power": "off"},
                        "cool": {"freezing_power": "on"}
                    },
                    "target_temperature": "freezing_temperature",
                    "current_temperature": "freezing_real_temperature",
                    "min_temp": -24,
                    "max_temp": -16,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                }
            },
            Platform.SWITCH: {
                "storage_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "freezing_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "storage_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "freezing_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "deep_cold_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "freezing_light_open_chose": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "open_door_tips_switch": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "telstar_saving_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                }
            },
            Platform.SELECT: {
                "flexzone_function": {
                    "options": {
                        "zero_degree": {"left_flexzone_temperature": "0"},
                        "treasure": {"left_flexzone_temperature": "2"},
                        "mother_baby": {"left_flexzone_temperature": "6"}
                    }
                },
                "ice_making_function": {
                    "options": {
                        "off": {"freezing_ice_machine_power": "off", "rapid_ice_making": "off"},
                        "rapid_ice_making": {"freezing_ice_machine_power": "on", "rapid_ice_making": "on"},
                        "normal_ice_making": {"freezing_ice_machine_power": "on", "rapid_ice_making": "off"}
                    }
                }
            },
            Platform.BINARY_SENSOR: {
                "storage_door_state": {
                    "device_class": BinarySensorDeviceClass.DOOR,
                },
                "freezer_door_state": {
                    "device_class": BinarySensorDeviceClass.DOOR,
                },
                "storage_door_open_overtime": {
                    "device_class": BinarySensorDeviceClass.PROBLEM
                },
                "freezer_door_open_overtime": {
                    "device_class": BinarySensorDeviceClass.PROBLEM
                },
                "freezing_all_ice_status": {
                    "device_class": BinarySensorDeviceClass.OCCUPANCY,
                    "rationale": ["invalid", "valid"]
                },
                "freezing_ice_machine_power": {
                    "device_class": BinarySensorDeviceClass.RUNNING,
                    "translation_key": "ice_status"
                }
            },
            Platform.SENSOR: {
                "storage_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "freezing_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "refrigeration_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "freezing_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "left_flexzone_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "flexzone_temperature"
                },
                "left_variable_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "flexzone_real_temperature"
                }
            }
        }
    },
    "310A1619": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.CLIMATE: {
                "storage_zone": {
                    "power": "storage_power",
                    "hvac_modes": {
                        "off": {"storage_power": "off"},
                        "cool": {"storage_power": "on"}
                    },
                    "target_temperature": "storage_temperature",
                    "current_temperature": "refrigeration_real_temperature",
                    "min_temp": 2,
                    "max_temp": 8,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                },
                "freezing_zone": {
                    "power": "freezing_power",
                    "hvac_modes": {
                        "off": {"freezing_power": "off"},
                        "cool": {"freezing_power": "on"}
                    },
                    "target_temperature": "freezing_temperature",
                    "current_temperature": "freezing_real_temperature",
                    "min_temp": -24,
                    "max_temp": -16,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                }
            },
            Platform.SWITCH: {
                "storage_power": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "freezing_power": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "storage_mode": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "freezing_mode": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "intelligent_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "daily"
                }
            },
            Platform.BINARY_SENSOR: {
                "storage_door_state": {
                    "device_class": BinarySensorDeviceClass.DOOR
                },
                "freezer_door_state": {
                    "device_class": BinarySensorDeviceClass.DOOR
                }
            },
            Platform.SENSOR: {
                "storage_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "freezing_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "refrigeration_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "freezing_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    "310A1696": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.CLIMATE: {
                "storage_zone": {
                    "power": "storage_power",
                    "hvac_modes": {
                        "off": {"storage_power": "off"},
                        "cool": {"storage_power": "on"}
                    },
                    "target_temperature": "storage_temperature",
                    "current_temperature": "refrigeration_real_temperature",
                    "min_temp": 2,
                    "max_temp": 8,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                },
                "freezing_zone": {
                    "hvac_modes": {
                        "cool": {}
                    },
                    "target_temperature": "freezing_temperature",
                    "current_temperature": "freezing_real_temperature",
                    "min_temp": -24,
                    "max_temp": -16,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                }
            },
            Platform.SWITCH: {
                "storage_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "storage_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "freezing_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "open_door_tips_switch": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "intelligent_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "daily"
                },
                "telstar_saving_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "silent_mode": {
                    "device_class": SwitchDeviceClass.SWITCH
                }
            },
            Platform.SELECT: {
                "flexzone_function": {
                    "options": {
                        "zero_degree": {"left_flexzone_temperature": "0"},
                        "treasure": {"left_flexzone_temperature": "2"},
                        "mother_baby": {"left_flexzone_temperature": "6"}
                    }
                },
                "cooling_time_start_hour": {
                    "options": {
                        "20": {"cooling_time_start_hour": "20"},
                        "21": {"cooling_time_start_hour": "21"},
                        "22": {"cooling_time_start_hour": "22"},
                        "23": {"cooling_time_start_hour": "23"}
                    }
                },
                "rise_time_start_hour": {
                    "options": {
                        "5": {"rise_time_start_hour": "5"},
                        "6": {"rise_time_start_hour": "6"},
                        "7": {"rise_time_start_hour": "7"},
                        "8": {"rise_time_start_hour": "8"}
                    }
                }
            },
            Platform.BINARY_SENSOR: {
                "storage_door_state": {
                    "device_class": BinarySensorDeviceClass.DOOR,
                },
                "storage_door_open_overtime": {
                    "device_class": BinarySensorDeviceClass.PROBLEM
                }
            },
            Platform.SENSOR: {
                "storage_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "freezing_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "refrigeration_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "freezing_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "left_flexzone_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "flexzone_temperature"
                },
                "left_variable_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "flexzone_real_temperature"
                }
            }
        }
    },
    "310A1233": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.CLIMATE: {
                "storage_zone": {
                    "power": "storage_power",
                    "hvac_modes": {
                        "off": {"storage_power": "off"},
                        "cool": {"storage_power": "on"}
                    },
                    "target_temperature": "storage_temperature",
                    "current_temperature": "refrigeration_real_temperature",
                    "min_temp": 2,
                    "max_temp": 8,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                },
                "freezing_zone": {
                    "power": "freezing_power",
                    "hvac_modes": {
                        "off": {"freezing_power": "off"},
                        "cool": {"freezing_power": "on"}
                    },
                    "target_temperature": "freezing_temperature",
                    "current_temperature": "freezing_real_temperature",
                    "min_temp": -24,
                    "max_temp": -16,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                }
            },
            Platform.SWITCH: {
                "storage_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "freezing_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "storage_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "freezing_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                }
            },
            Platform.SELECT: {
                "temp_humidity_precision_control": {
                    "options": {
                        "fruits_vegetables": {"left_flexzone_temperature": "6", "right_flexzone_temperature": "6"},
                        "treasures": {"left_flexzone_temperature": "2", "right_flexzone_temperature": "2"},
                        "cold_drinks": {"left_flexzone_temperature": "-3", "right_flexzone_temperature": "-3"}
                    }
                }
            },
            Platform.BINARY_SENSOR: {
                "storage_door_state": {
                    "device_class": BinarySensorDeviceClass.DOOR,
                },
                "storage_door_open_overtime": {
                    "device_class": BinarySensorDeviceClass.PROBLEM
                }
            },
            Platform.SENSOR: {
                "storage_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "freezing_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "refrigeration_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "freezing_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "left_flexzone_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "flexzone_temperature"
                },
                "left_variable_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "flexzone_real_temperature"
                }
            }
        }
    },
    "310A1395": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.CLIMATE: {
                "storage_zone": {
                    "power": "storage_power",
                    "hvac_modes": {
                        "off": {"storage_power": "off"},
                        "cool": {"storage_power": "on"}
                    },
                    "target_temperature": "storage_temperature",
                    "current_temperature": "refrigeration_real_temperature",
                    "min_temp": 2,
                    "max_temp": 8,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                },
                "freezing_zone": {
                    "power": "freezing_power",
                    "hvac_modes": {
                        "off": {"freezing_power": "off"},
                        "cool": {"freezing_power": "on"}
                    },
                    "target_temperature": "freezing_temperature",
                    "current_temperature": "freezing_real_temperature",
                    "min_temp": -24,
                    "max_temp": -16,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                }
            },
            Platform.SWITCH: {
                "storage_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "freezing_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "left_flexzone_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "storage_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "freezing_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "deep_cold_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "open_door_tips_switch": {
                    "device_class": SwitchDeviceClass.SWITCH,
                }
            },
            Platform.SELECT: {
                "dsp_sterilization_mode": {
                    "options": {
                        "daily_mode": {"electronic_clean_strong": "off"},
                        "strong_mode": {"electronic_clean_strong": "on"}
                    }
                },
                "ice_making_function": {
                    "options": {
                        "off": {"freezing_ice_machine_power": "off", "rapid_ice_making": "off"},
                        "rapid_ice_making": {"freezing_ice_machine_power": "on", "rapid_ice_making": "on"},
                        "normal_ice_making": {"freezing_ice_machine_power": "on", "rapid_ice_making": "off"}
                    }
                },
                "open_door_warning_time": {
                    "options": {
                        "30": {"open_door_warning_time": "3"},
                        "40": {"open_door_warning_time": "4"},
                        "50": {"open_door_warning_time": "5"},
                        "60": {"open_door_warning_time": "6"},
                        "70": {"open_door_warning_time": "7"},
                        "80": {"open_door_warning_time": "8"},
                        "90": {"open_door_warning_time": "9"},
                        "100": {"open_door_warning_time": "10"},
                        "110": {"open_door_warning_time": "11"},
                        "120": {"open_door_warning_time": "12"},
                        "130": {"open_door_warning_time": "13"},
                        "140": {"open_door_warning_time": "14"},
                        "150": {"open_door_warning_time": "15"},
                        "160": {"open_door_warning_time": "16"},
                        "170": {"open_door_warning_time": "17"},
                        "180": {"open_door_warning_time": "18"},
                        "190": {"open_door_warning_time": "19"},
                        "200": {"open_door_warning_time": "20"},
                        "210": {"open_door_warning_time": "21"},
                        "220": {"open_door_warning_time": "22"},
                        "230": {"open_door_warning_time": "23"},
                        "240": {"open_door_warning_time": "24"},
                        "250": {"open_door_warning_time": "25"},
                        "260": {"open_door_warning_time": "26"},
                        "270": {"open_door_warning_time": "27"},
                        "280": {"open_door_warning_time": "28"},
                        "290": {"open_door_warning_time": "29"},
                        "300": {"open_door_warning_time": "30"}
                    }
                }
            },
            Platform.BINARY_SENSOR: {
                "storage_door_state": {
                    "device_class": BinarySensorDeviceClass.DOOR,
                },
                "freezer_door_state": {
                    "device_class": BinarySensorDeviceClass.DOOR,
                },
                "storage_door_open_overtime": {
                    "device_class": BinarySensorDeviceClass.PROBLEM
                },
                "freezer_door_open_overtime": {
                    "device_class": BinarySensorDeviceClass.PROBLEM
                },
                "freezing_all_ice_status": {
                    "device_class": BinarySensorDeviceClass.OCCUPANCY,
                    "rationale": ["invalid", "valid"]
                },
                "freezing_ice_machine_power": {
                    "device_class": BinarySensorDeviceClass.RUNNING,
                    "translation_key": "ice_status"
                },
                "freezer_icemaker_water_shortage": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                    "rationale": ["normal", "shortage"]
                }
            },
            Platform.SENSOR: {
                "storage_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "freezing_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "refrigeration_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "freezing_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "left_flexzone_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "flexzone_temperature"
                },
                "left_variable_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "flexzone_real_temperature"
                },
                "electronic_clean_timeout": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    "310A2042": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.CLIMATE: {
                "storage_zone": {
                    "power": "storage_power",
                    "hvac_modes": {
                        "off": {"storage_power": "off"},
                        "cool": {"storage_power": "on"}
                    },
                    "target_temperature": "storage_temperature",
                    "current_temperature": "refrigeration_real_temperature",
                    "min_temp": 2,
                    "max_temp": 8,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                },
                "freezing_zone": {
                    "power": "freezing_power",
                    "hvac_modes": {
                        "off": {"freezing_power": "off"},
                        "cool": {"freezing_power": "on"}
                    },
                    "target_temperature": "freezing_temperature",
                    "current_temperature": "freezing_real_temperature",
                    "min_temp": -24,
                    "max_temp": -16,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                }
            },
            Platform.SWITCH: {
                "storage_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "freezing_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "left_flexzone_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "flexzone_power"
                },
                "storage_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "freezing_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "deep_cold_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "open_door_tips_switch": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "freezing_light_open_chose": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "telstar_saving_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "silent_mode": {
                    "device_class": SwitchDeviceClass.SWITCH,
                }
            },
            Platform.SELECT: {
                "dsp_sterilization_mode": {
                    "translation_key": "smell_purify_mode",
                    "options_translation_keys": ["daily_mode", "strong_mode"],
                    "options": {
                        "daily_mode": {"electronic_clean_strong": "off"},
                        "strong_mode": {"electronic_clean_strong": "on"}
                    }
                },
                "ice_making_function": {
                    "translation_key": "ice_making_mode",
                    "options_translation_keys": ["off", "rapid_ice_making", "normal_ice_making"],
                    "options": {
                        "off": {"freezing_ice_machine_power": "off", "rapid_ice_making": "off"},
                        "rapid_ice_making": {"freezing_ice_machine_power": "on", "rapid_ice_making": "on"},
                        "normal_ice_making": {"freezing_ice_machine_power": "on", "rapid_ice_making": "off"}
                    }
                },
                "open_door_warning_time": {
                    "options_translation_keys": ["30", "40", "50", "60", "70", "80", "90", "100", "110", "120", "130", "140", "150", "160", "170", "180", "190", "200", "210", "220", "230", "240", "250", "260", "270", "280", "290", "300"],
                    "options": {
                        "30": {"open_door_warning_time": "3"},
                        "40": {"open_door_warning_time": "4"},
                        "50": {"open_door_warning_time": "5"},
                        "60": {"open_door_warning_time": "6"},
                        "70": {"open_door_warning_time": "7"},
                        "80": {"open_door_warning_time": "8"},
                        "90": {"open_door_warning_time": "9"},
                        "100": {"open_door_warning_time": "10"},
                        "110": {"open_door_warning_time": "11"},
                        "120": {"open_door_warning_time": "12"},
                        "130": {"open_door_warning_time": "13"},
                        "140": {"open_door_warning_time": "14"},
                        "150": {"open_door_warning_time": "15"},
                        "160": {"open_door_warning_time": "16"},
                        "170": {"open_door_warning_time": "17"},
                        "180": {"open_door_warning_time": "18"},
                        "190": {"open_door_warning_time": "19"},
                        "200": {"open_door_warning_time": "20"},
                        "210": {"open_door_warning_time": "21"},
                        "220": {"open_door_warning_time": "22"},
                        "230": {"open_door_warning_time": "23"},
                        "240": {"open_door_warning_time": "24"},
                        "250": {"open_door_warning_time": "25"},
                        "260": {"open_door_warning_time": "26"},
                        "270": {"open_door_warning_time": "27"},
                        "280": {"open_door_warning_time": "28"},
                        "290": {"open_door_warning_time": "29"},
                        "300": {"open_door_warning_time": "30"}
                    }
                },
                "cooling_time_start_hour": {
                    "options": {
                        "20": {"cooling_time_start_hour": "20"},
                        "21": {"cooling_time_start_hour": "21"},
                        "22": {"cooling_time_start_hour": "22"},
                        "23": {"cooling_time_start_hour": "23"}
                    }
                },
                "rise_time_start_hour": {
                    "options": {
                        "5": {"rise_time_start_hour": "5"},
                        "6": {"rise_time_start_hour": "6"},
                        "7": {"rise_time_start_hour": "7"},
                        "8": {"rise_time_start_hour": "8"}
                    }
                }
            },
            Platform.BINARY_SENSOR: {
                "storage_door_state": {
                    "device_class": BinarySensorDeviceClass.DOOR,
                },
                "freezer_door_state": {
                    "device_class": BinarySensorDeviceClass.DOOR,
                },
                "storage_door_open_overtime": {
                    "device_class": BinarySensorDeviceClass.PROBLEM
                },
                "freezer_door_open_overtime": {
                    "device_class": BinarySensorDeviceClass.PROBLEM
                },
                "freezing_all_ice_status": {
                    "device_class": BinarySensorDeviceClass.OCCUPANCY,
                    "rationale": ["invalid", "valid"]
                },
                "freezing_ice_machine_power": {
                    "device_class": BinarySensorDeviceClass.RUNNING,
                    "translation_key": "ice_status"
                },
                "freezer_icemaker_water_shortage": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                    "rationale": ["normal", "shortage"],
                    "translation_key": "ice_water_reservoir_shortage"
                },
                "flexzone_door_state": {
                    "device_class": BinarySensorDeviceClass.DOOR
                },
                "variable_door_open_overtime": {
                    "device_class": BinarySensorDeviceClass.PROBLEM
                },
                "microcrystal_fresh": {},
                "electronic_smell": {}
            },
            Platform.SENSOR: {
                "storage_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "freezing_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "refrigeration_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "freezing_real_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "left_flexzone_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "flexzone_setting_temperature"
                },
                "electronic_clean_timeout": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "smell_purify_remaining_time"
                },
                "right_flexzone_temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "right_flexzone_temperature"
                },
                "variable_mode": {
                    "device_class": SensorDeviceClass.ENUM,
                    "options": [
                        "none_mode",
                        "soft_freezing_mode",
                        "zero_fresh_mode",
                        "cold_drink_mode",
                        "fresh_product_mode",
                        "partial_freezing_mode",
                        "dry_zone_mode",
                        "freeze_warm_mode",
                        "freeze_mode"
                    ]
                }
            }
        }
    }
}
