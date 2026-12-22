from copy import deepcopy

from custom_components.midea_smart_home.device_mapping._common import *

DEVICE_MAPPING = {
    "default": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.WATER_HEATER: {
                "water_heater": {
                    "power": "power",
                    "operation_list": {
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "shower"}
                    },
                    "target_temperature": "temperature",
                    "current_temperature": "out_water_tem",
                    "min_temp": 32,
                    "max_temp": 65,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "cold_water_master": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "cold_water_dot": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "cold_water": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "cold_water_pressure": {
                    "device_class": SwitchDeviceClass.SWITCH,
                }
            },
            Platform.SELECT: {
                "cold_water_conservation": {
                    "options": {
                        "off": {"cold_water_conservation": "off"},
                        "on": {"cold_water_conservation": "on"}
                    }
                }
            },
            Platform.BINARY_SENSOR: {
                "feedback": {
                    "device_class": BinarySensorDeviceClass.RUNNING
                }
            },
            Platform.SENSOR: {
                "out_water_tem": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "return_water_tem": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "in_water_tem": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "temp_set"
                },
                "water_volume": {
                    "device_class": SensorDeviceClass.VOLUME_FLOW_RATE,
                    "unit_of_measurement": LITERS_PER_HOUR,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    "default_gas_water_heater": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.WATER_HEATER: {
                "water_heater": {
                    "power": "power",
                    "operation_list": {
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "shower"}
                    },
                    "target_temperature": "temperature",
                    "current_temperature": "out_water_tem",
                    "min_temp": 32,
                    "max_temp": 65,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "cold_water_master": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "cold_water": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "cold_water_dot": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "cold_water_pressure": {
                    "device_class": SwitchDeviceClass.SWITCH,
                }
            },
            Platform.SELECT: {
                "cold_water_conservation": {
                    "options": {
                        "off": {"cold_water_conservation": "off"},
                        "on": {"cold_water_conservation": "on"}
                    }
                }
            },
            Platform.BINARY_SENSOR: {
                "feedback": {
                    "device_class": BinarySensorDeviceClass.RUNNING
                }
            },
            Platform.SENSOR: {
                "out_water_tem": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "return_water_tem": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "in_water_tem": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "temp_set"
                },
                "water_volume": {
                    "device_class": SensorDeviceClass.VOLUME_FLOW_RATE,
                    "unit_of_measurement": LITERS_PER_HOUR,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    "5110186B": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.WATER_HEATER: {
                "water_heater": {
                    "power": "power",
                    "operation_list": {
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "shower"}
                    },
                    "target_temperature": "temperature",
                    "current_temperature": "out_water_tem",
                    "min_temp": 32,
                    "max_temp": 65,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_WHOLE
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "cold_water_master": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "cold_water_dot": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "cold_water_pressure": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "change_litre_switch": {
                    "device_class": SwitchDeviceClass.SWITCH,
                }
            },
            Platform.SELECT: {
                "cold_water_conservation": {
                    "options": {
                        "off": {"cold_water_conservation": "off"},
                        "on": {"cold_water_conservation": "on"}
                    }
                },
                "mode": {
                    "translation_key": "e3_mode",
                    "options": {
                        "shower": {"mode": "shower"},
                        "kitchen": {"mode": "kitchen"},
                        "high_temperature": {"mode": "high_temperature"}
                    }
                }
            },
            Platform.BINARY_SENSOR: {
                "feedback": {
                    "device_class": BinarySensorDeviceClass.RUNNING
                }
            },
            Platform.SENSOR: {
                "out_water_tem": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "return_water_tem": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "in_water_tem": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "temp_set"
                },
                "water_volume": {
                    "device_class": SensorDeviceClass.VOLUME_FLOW_RATE,
                    "unit_of_measurement": LITERS_PER_HOUR,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    ("511018ZV", "511CX916"): {
        "rationale": ["off", "on"],
        "calculate": {
            "get": [
                {
                    "lvalue": "[temperature_half]",
                    "rvalue": "float([temperature]) / 2"
                },
                {
                    "lvalue": "[out_water_tem_half]",
                    "rvalue": "float([out_water_tem]) / 2"
                },
                {
                    "lvalue": "[return_water_tem_half]",
                    "rvalue": "float([return_water_tem]) / 2"
                }
            ],
            "set": [
                {
                    "lvalue": "[temperature]",
                    "rvalue": "int(float([temperature_half]) * 2)"
                }
            ]
        },
        "entities": {
            Platform.WATER_HEATER: {
                "water_heater": {
                    "power": "power",
                    "operation_list": {
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "shower"}
                    },
                    "target_temperature": "temperature_half",
                    "current_temperature": "out_water_tem_half",
                    "min_temp": 32,
                    "max_temp": 65,
                    "temperature_unit": UnitOfTemperature.CELSIUS,
                    "precision": PRECISION_HALVES
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "cold_water_master": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "cold_water": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "cold_water_dot": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "cold_water_pressure": {
                    "device_class": SwitchDeviceClass.SWITCH,
                }
            },
            Platform.SELECT: {
                "cold_water_conservation": {
                    "options": {
                        "off": {"cold_water_conservation": "off"},
                        "on": {"cold_water_conservation": "on"}
                    }
                }
            },
            Platform.BINARY_SENSOR: {
                "feedback": {
                    "device_class": BinarySensorDeviceClass.RUNNING
                }
            },
            Platform.SENSOR: {
                "out_water_tem_half": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "out_water_tem"
                },
                "return_water_tem_half": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "return_water_tem"
                },
                "in_water_tem": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "temperature_half": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "temp_set"
                },
                "water_volume": {
                    "device_class": SensorDeviceClass.VOLUME_FLOW_RATE,
                    "unit_of_measurement": LITERS_PER_HOUR,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    }
}

def with_cx916_native_status(mapping: dict) -> dict:
    """Expose the native CX916 status without altering its control range or options."""
    result = deepcopy(mapping)
    for key in ("initial_query", "polling_query"):
        queries = result.setdefault(key, [{}])
        if {"status"} not in queries:
            queries.append({"status"})
    result["entities"][Platform.SENSOR].update({
        "mode": {},
        "power_level": {},
        "type_machine": {},
        "capacity": {},
        "error_code": {},
        "change_litre": {},
        "bath_out_volume": {"unit_of_measurement": UnitOfVolume.LITERS},
        "bathtub_water_level": {"unit_of_measurement": UnitOfVolume.LITERS},
        "cold_water_ai": {},
        "change_litre_switch": {},
        "bathtub": {},
        "safe": {},
    })
    return result
