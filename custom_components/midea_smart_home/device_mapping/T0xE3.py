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
    }
}

# This LAN model reports the target, outlet and return in half-degree units.
# Keep the raw keys for Lua and calculate separate values for the entities.
half_degree_mapping = deepcopy(DEVICE_MAPPING["default_gas_water_heater"])
half_degree_fields = ("temperature", "out_water_tem", "return_water_tem")
half_degree_mapping["default_values"] = dict.fromkeys(half_degree_fields)
half_degree_mapping["calculate"] = {
    "get": [
        {
            "lvalue": f"[{field}_celsius]",
            "rvalue": f"float([{field}]) / 2 if [{field}] != None else None"
        }
        for field in half_degree_fields
    ]
}
for field in half_degree_fields:
    half_degree_mapping["entities"][Platform.SENSOR][field]["attribute"] = (
        f"{field}_celsius"
    )

half_degree_mapping["entities"][Platform.WATER_HEATER]["water_heater"].update({
    "target_temperature": "temperature_celsius",
    "current_temperature": "out_water_tem_celsius",
    "target_temperature_command": {"attribute": "temperature", "multiplier": 2},
    "precision": PRECISION_HALVES
})
DEVICE_MAPPING[("jslq27_m10s_gt", "511018ZV")] = {
    "lan_only": True,
    **half_degree_mapping
}
