from custom_components.midea_smart_home.device_mapping._common import *

DEVICE_MAPPING = {
    "default": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.SWITCH: {
                "power_switch": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "power"
                },
                "cleaning_switch": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "forced_deice_switch": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "uv_sterilization_switch": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "uvswitch"
                }
            },
            Platform.SELECT: {
                "ice_making_mode": {
                    "options": {
                        "big": {"ice_making_mode": "big"},
                        "small": {"ice_making_mode": "small"}
                    },
                    "ignore_values": ["invalid"],
                    "translation_key": "ice_making_function"
                }
            },
            Platform.SENSOR: {
                "error_type": {
                    "device_class": SensorDeviceClass.ENUM,
                    "translation_key": "error_code"
                },
                "alarm_status_identifier": {
                    "device_class": SensorDeviceClass.ENUM
                }
            }
        }
    },
    "default_ice_machine": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.SWITCH: {
                "power_switch": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "power"
                },
                "cleaning_switch": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "forced_deice_switch": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "uv_sterilization_switch": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "uvswitch"
                }
            },
            Platform.SELECT: {
                "ice_making_mode": {
                    "options": {
                        "big": {"ice_making_mode": "big"},
                        "small": {"ice_making_mode": "small"}
                    },
                    "ignore_values": ["invalid"],
                    "translation_key": "ice_making_function"
                }
            },
            Platform.SENSOR: {
                "error_type": {
                    "device_class": SensorDeviceClass.ENUM,
                    "translation_key": "error_code"
                },
                "alarm_status_identifier": {
                    "device_class": SensorDeviceClass.ENUM
                }
            }
        }
    },
    "333Q1669": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.SWITCH: {
                "power_switch": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "power"
                },
                "cleaning_switch": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "forced_deice_switch": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "uv_sterilization_switch": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "uvswitch"
                }
            },
            Platform.SELECT: {
                "ice_making_mode": {
                    "options": {
                        "big": {"ice_making_mode": "big"},
                        "small": {"ice_making_mode": "small"}
                    },
                    "ignore_values": ["invalid"],
                    "translation_key": "ice_making_function"
                }
            },
            Platform.SENSOR: {
                "error_type": {
                    "device_class": SensorDeviceClass.ENUM,
                    "translation_key": "error_code"
                },
                "alarm_status_identifier": {
                    "device_class": SensorDeviceClass.ENUM
                }
            }
        }
    }
}
