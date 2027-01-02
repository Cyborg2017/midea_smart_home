from custom_components.midea_smart_home.device_mapping._common import *

DEVICE_MAPPING = {
    "default": {
        "rationale": ["off", "on"],
        "calculate": {
            "get": [
                {
                    "lvalue": "[power_consumption_once]",
                    "rvalue": "float([power_consumption] / 1000.0)"
                },
                {
                    "lvalue": "[water_consumption_once]",
                    "rvalue": "float([water_consumption] / 10.0)"
                },
            ],
        },
        "entities": {
            Platform.LOCK: {
                "lock": {
                    "translation_key": "child_lock"
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"],
                },
                "nightly": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "steam_wash": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "ultraviolet_lamp": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["0", "1"]
                },
                "microbubble": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1]
                },
                "wind_dispel": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["0", "1"]
                },
                "cycle_memory": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "command": {"protocol_v": 2}
                }
            },
            Platform.SELECT: {
                "mode": {
                    "options": {
                        "normal": {"mode": "normal"},
                        "factory_test": {"mode": "factory_test"},
                        "service": {"mode": "service"},
                        "normal_continus": {"mode": "normal_continus"}
                    }
                },
                "program": {
                    "options": {
                        "air_wash": {"program": "air_wash"},
                        "baby_clothes": {"program": "baby_clothes"},
                        "big": {"program": "big"},
                        "clean_stains": {"program": "clean_stains"},
                        "cold_wash": {"program": "cold_wash"},
                        "cotton": {"program": "cotton"},
                        "deep_ssp": {"program": "deep_ssp"},
                        "deep_tub_clean": {"program": 163},
                        "down_jacket": {"program": "down_jacket"},
                        "enzyme": {"program": "enzyme"},
                        "fast_wash": {"program": "fast_wash"},
                        "fast_wash_30": {"program": "fast_wash_30"},
                        "fiber": {"program": "fiber"},
                        "hanfu_autumn_winter": {"program": "hanfu_autumn_winter"},
                        "hanfu_spring_summer": {"program": "hanfu_spring_summer"},
                        "intelligent": {"program": "intelligent"},
                        "jacket": {"program": "jacket"},
                        "jean": {"program": "jean"},
                        "mixed_wash": {"program": "mixed_wash"},
                        "new_clothes_wash": {"program": "new_clothes_wash"},
                        "outdoor": {"program": "outdoor"},
                        "remove_mite_wash": {"program": "remove_mite_wash"},
                        "rinsing_dehydration": {"program": "rinsing_dehydration"},
                        "shirt": {"program": "shirt"},
                        "silk": {"program": "silk"},
                        "single_dehytration": {"program": "single_dehytration"},
                        "single_drying": {"program": "single_drying"},
                        "soak_stain": {"program": "water_steep"},
                        "sport_clothes": {"program": "sport_clothes"},
                        "spring_autumn_wash": {"program": "spring_autumn_wash"},
                        "ssp": {"program": "ssp"},
                        "steam_sterilize_wash": {"program": "steam_sterilize_wash"},
                        "steep": {"program": "steep"},
                        "sterilize_wash": {"program": "sterilize_wash"},
                        "summer_wash": {"program": "summer_wash"},
                        "super_clean": {"program": 80},
                        "underwear": {"program": "underwear"},
                        "wash_drying_60": {"program": "wash_drying_60"},
                        "winter_wash": {"program": "wash"},
                        "wool": {"program": "wool"},
                        "yoga_clothes": {"program": 147}
                    }
                },
                "dehydration_speed": {
                    "options": {
                        "no_spin": {"dehydration_speed": "0"},
                        "400rpm": {"dehydration_speed": "400"},
                        "600rpm": {"dehydration_speed": "600"},
                        "800rpm": {"dehydration_speed": "800"},
                        "1000rpm": {"dehydration_speed": "1000"},
                        "1200rpm": {"dehydration_speed": "1200"},
                        "1400rpm": {"dehydration_speed": "1400"}
                    }
                },
                "soak_count": {
                    "options": {
                        "1_time": {"soak_count": "1"},
                        "2_times": {"soak_count": "2"},
                        "3_times": {"soak_count": "3"},
                        "4_times": {"soak_count": "4"}
                    }
                },
                "water_level": {
                    "options": {
                        "auto": {"water_level": "auto"},
                        "l1": {"water_level": "low"},
                        "l2": {"water_level": "mid"},
                        "l3": {"water_level": "high"},
                        "l4": {"water_level": "4"}
                    }
                },
                "detergent": {
                    "options": {
                        "smart": {"detergent": "4"},
                        "off": {"detergent": "0"},
                        "l1": {"detergent": "1"},
                        "l2": {"detergent": "2"},
                        "l3": {"detergent": "3"},
                        "l4": {"detergent": "5"}
                    }
                },
                "softener": {
                    "options": {
                        "off": {"softener": "0"},
                        "auto": {"softener": "1"},
                        "l1": {"softener": "2"},
                        "l2": {"softener": "3"},
                        "l3": {"softener": "4"},
                        "l4": {"softener": "5"}
                    }
                },
                "dehydration_time": {
                    "options": {
                        "8_mins": {"dehydration_time": 0},
                        "9_mins": {"dehydration_time": 1},
                        "10_mins": {"dehydration_time": 2},
                        "11_mins": {"dehydration_time": 3},
                        "12_mins": {"dehydration_time": 4}
                    }
                },
                "wash_time": {
                    "options": {
                        "l1": {"wash_time": 0},
                        "l2": {"wash_time": 1},
                        "l3": {"wash_time": 2},
                        "l4": {"wash_time": 3},
                        "l5": {"wash_time": 4}
                    }
                },
                "temperature": {
                    "options": {
                        "cold_water": {"temperature": "0"},
                        "20c": {"temperature": "20"},
                        "30c": {"temperature": "30"},
                        "40c": {"temperature": "40"},
                        "60c": {"temperature": "60"},
                        "95c": {"temperature": "95"}
                    }
                },
                "stains": {
                    "options": {
                        "off": {"stains": "0"},
                        "sauce": {"stains": "83"},
                        "fruit": {"stains": "85"},
                        "makeup": {"stains": "84"}
                    }
                },
                "dryer": {
                    "options": {
                        "off": {"dryer": "0"},
                        "low_temp_dry": {"dryer": "3"},
                        "high_temp_dry": {"dryer": "1"},
                        "30_min": {"dryer": "4"},
                        "60_min": {"dryer": "5"},
                        "90_min": {"dryer": "6"},
                        "120_min": {"dryer": "7"},
                        "180_min": {"dryer": "11"}
                    }
                },
                "fresh_air_time": {
                    "options": {
                        "2_hours": {"fresh_air_time": 2},
                        "4_hours": {"fresh_air_time": 4},
                        "6_hours": {"fresh_air_time": 6},
                        "8_hours": {"fresh_air_time": 8}
                    },
                    "command": {"protocol_v": 2}
                }
            },
            Platform.BINARY_SENSOR: {
                "door_opened": {
                    "device_class": BinarySensorDeviceClass.OPENING,
                },
                "detergent_lack": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "softener_lack": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "bucket_water_overheating": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "down_light": {
                    "device_class": BinarySensorDeviceClass.OPENING
                }
            },
            Platform.SENSOR: {
                "running_status": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "remain_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "progress": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "error_code": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "wash_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "dehydration_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "water_consumption_once": {
                    "device_class": SensorDeviceClass.VOLUME,
                    "unit_of_measurement": UnitOfVolume.LITERS,
                    "state_class": SensorStateClass.TOTAL,
                    "suggested_display_precision": 1
                },
                "power_consumption_once": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": "kWh",
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 3
                }
            }
        }
    },
    "default_front_load_washer": {
        "rationale": ["off", "on"],
        "calculate": {
            "get": [
                {
                    "lvalue": "[power_consumption_once]",
                    "rvalue": "float([power_consumption] / 1000.0)"
                },
                {
                    "lvalue": "[water_consumption_once]",
                    "rvalue": "float([water_consumption] / 10.0)"
                },
            ],
        },
        "entities": {
            Platform.LOCK: {
                "lock": {
                    "translation_key": "child_lock"
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"],
                },
                "nightly": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "steam_wash": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "ultraviolet_lamp": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["0", "1"]
                },
                "microbubble": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1]
                },
                "wind_dispel": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["0", "1"]
                },
                "cycle_memory": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "command": {"protocol_v": 2}
                }
            },
            Platform.SELECT: {
                "mode": {
                    "options": {
                        "normal": {"mode": "normal"},
                        "factory_test": {"mode": "factory_test"},
                        "service": {"mode": "service"},
                        "normal_continus": {"mode": "normal_continus"}
                    }
                },
                "program": {
                    "options": {
                        "air_wash": {"program": "air_wash"},
                        "baby_clothes": {"program": "baby_clothes"},
                        "big": {"program": "big"},
                        "clean_stains": {"program": "clean_stains"},
                        "cold_wash": {"program": "cold_wash"},
                        "cotton": {"program": "cotton"},
                        "deep_ssp": {"program": "deep_ssp"},
                        "deep_tub_clean": {"program": 163},
                        "down_jacket": {"program": "down_jacket"},
                        "enzyme": {"program": "enzyme"},
                        "fast_wash": {"program": "fast_wash"},
                        "fast_wash_30": {"program": "fast_wash_30"},
                        "fiber": {"program": "fiber"},
                        "hanfu_autumn_winter": {"program": "hanfu_autumn_winter"},
                        "hanfu_spring_summer": {"program": "hanfu_spring_summer"},
                        "intelligent": {"program": "intelligent"},
                        "jacket": {"program": "jacket"},
                        "jean": {"program": "jean"},
                        "mixed_wash": {"program": "mixed_wash"},
                        "new_clothes_wash": {"program": "new_clothes_wash"},
                        "outdoor": {"program": "outdoor"},
                        "remove_mite_wash": {"program": "remove_mite_wash"},
                        "rinsing_dehydration": {"program": "rinsing_dehydration"},
                        "shirt": {"program": "shirt"},
                        "silk": {"program": "silk"},
                        "single_dehytration": {"program": "single_dehytration"},
                        "single_drying": {"program": "single_drying"},
                        "soak_stain": {"program": "water_steep"},
                        "sport_clothes": {"program": "sport_clothes"},
                        "spring_autumn_wash": {"program": "spring_autumn_wash"},
                        "ssp": {"program": "ssp"},
                        "steam_sterilize_wash": {"program": "steam_sterilize_wash"},
                        "steep": {"program": "steep"},
                        "sterilize_wash": {"program": "sterilize_wash"},
                        "summer_wash": {"program": "summer_wash"},
                        "super_clean": {"program": 80},
                        "underwear": {"program": "underwear"},
                        "wash_drying_60": {"program": "wash_drying_60"},
                        "winter_wash": {"program": "wash"},
                        "wool": {"program": "wool"},
                        "yoga_clothes": {"program": 147}
                    }
                },
                "dehydration_speed": {
                    "options": {
                        "no_spin": {"dehydration_speed": "0"},
                        "400rpm": {"dehydration_speed": "400"},
                        "600rpm": {"dehydration_speed": "600"},
                        "800rpm": {"dehydration_speed": "800"},
                        "1000rpm": {"dehydration_speed": "1000"},
                        "1200rpm": {"dehydration_speed": "1200"},
                        "1400rpm": {"dehydration_speed": "1400"}
                    }
                },
                "soak_count": {
                    "options": {
                        "1_time": {"soak_count": "1"},
                        "2_times": {"soak_count": "2"},
                        "3_times": {"soak_count": "3"},
                        "4_times": {"soak_count": "4"}
                    }
                },
                "water_level": {
                    "options": {
                        "auto": {"water_level": "auto"},
                        "l1": {"water_level": "low"},
                        "l2": {"water_level": "mid"},
                        "l3": {"water_level": "high"},
                        "l4": {"water_level": "4"}
                    }
                },
                "detergent": {
                    "options": {
                        "smart": {"detergent": "4"},
                        "off": {"detergent": "0"},
                        "l1": {"detergent": "1"},
                        "l2": {"detergent": "2"},
                        "l3": {"detergent": "3"},
                        "l4": {"detergent": "5"}
                    }
                },
                "softener": {
                    "options": {
                        "off": {"softener": "0"},
                        "auto": {"softener": "1"},
                        "l1": {"softener": "2"},
                        "l2": {"softener": "3"},
                        "l3": {"softener": "4"},
                        "l4": {"softener": "5"}
                    }
                },
                "dehydration_time": {
                    "options": {
                        "8_mins": {"dehydration_time": 0},
                        "9_mins": {"dehydration_time": 1},
                        "10_mins": {"dehydration_time": 2},
                        "11_mins": {"dehydration_time": 3},
                        "12_mins": {"dehydration_time": 4}
                    }
                },
                "wash_time": {
                    "options": {
                        "l1": {"wash_time": 0},
                        "l2": {"wash_time": 1},
                        "l3": {"wash_time": 2},
                        "l4": {"wash_time": 3},
                        "l5": {"wash_time": 4}
                    }
                },
                "temperature": {
                    "options": {
                        "cold_water": {"temperature": "0"},
                        "20c": {"temperature": "20"},
                        "30c": {"temperature": "30"},
                        "40c": {"temperature": "40"},
                        "60c": {"temperature": "60"},
                        "95c": {"temperature": "95"}
                    }
                },
                "stains": {
                    "options": {
                        "off": {"stains": "0"},
                        "sauce": {"stains": "83"},
                        "fruit": {"stains": "85"},
                        "makeup": {"stains": "84"}
                    }
                },
                "dryer": {
                    "options": {
                        "off": {"dryer": "0"},
                        "low_temp_dry": {"dryer": "3"},
                        "high_temp_dry": {"dryer": "1"},
                        "30_min": {"dryer": "4"},
                        "60_min": {"dryer": "5"},
                        "90_min": {"dryer": "6"},
                        "120_min": {"dryer": "7"},
                        "180_min": {"dryer": "11"}
                    }
                },
                "fresh_air_time": {
                    "options": {
                        "2_hours": {"fresh_air_time": 2},
                        "4_hours": {"fresh_air_time": 4},
                        "6_hours": {"fresh_air_time": 6},
                        "8_hours": {"fresh_air_time": 8}
                    },
                    "command": {"protocol_v": 2}
                }
            },
            Platform.BINARY_SENSOR: {
                "door_opened": {
                    "device_class": BinarySensorDeviceClass.OPENING,
                },
                "detergent_lack": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "softener_lack": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "bucket_water_overheating": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "down_light": {
                    "device_class": BinarySensorDeviceClass.OPENING
                }
            },
            Platform.SENSOR: {
                "running_status": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "remain_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "progress": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "error_code": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "wash_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "dehydration_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "water_consumption_once": {
                    "device_class": SensorDeviceClass.VOLUME,
                    "unit_of_measurement": UnitOfVolume.LITERS,
                    "state_class": SensorStateClass.TOTAL,
                    "suggested_display_precision": 1
                },
                "power_consumption_once": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": "kWh",
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 3
                }
            }
        }
    },
    "td10ve40": { # sn8: "38133671"
        "rationale": ["off", "on"],
        "calculate": {
            "get": [
                {
                    "lvalue": "[power_consumption_once]",
                    "rvalue": "float([power_consumption] / 1000.0)"
                },
                {
                    "lvalue": "[water_consumption_once]",
                    "rvalue": "float([water_consumption] / 10.0)"
                },
            ],
        },
        "entities": {
            Platform.LOCK: {
                "lock": {
                    "translation_key": "child_lock"
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"],
                },
                "nightly": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "wind_dispel": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["0", "1"]
                },
                "cycle_memory": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "command": {"protocol_v": 2}
                }
            },
            Platform.SELECT: {
                "mode": {
                    "options": {
                        "normal": {"mode": "normal"},
                        "factory_test": {"mode": "factory_test"},
                        "service": {"mode": "service"},
                        "normal_continus": {"mode": "normal_continus"}
                    }
                },
                "program": {
                    "options": {
                        "air_wash": {"program": "air_wash"},
                        "baby_clothes": {"program": "water_cotton"},
                        "big": {"program": "big"},
                        "clean_stains": {"program": "clean_stains"},
                        "cold_wash": {"program": "water_cold_wash"},
                        "cotton": {"program": "new_water_cotton"},
                        "deep_ssp": {"program": 163},
                        "down_jacket": {"program": "down_jacket"},
                        "enzyme": {"program": "enzyme"},
                        "fast_wash": {"program": "fast_wash"},
                        "fast_wash_30": {"program": "fast_wash_30"},
                        "fiber": {"program": "water_fiber"},
                        "intelligent": {"program": "water_intelligent"},
                        "jacket": {"program": "jacket"},
                        "jean": {"program": "jean"},
                        "mixed_wash": {"program": "water_mixed_wash"},
                        "new_clothes_wash": {"program": "new_clothes_wash"},
                        "outdoor": {"program": "water_outdoor"},
                        "remove_mite_wash": {"program": "water_remove_mite_wash"},
                        "rinsing_dehydration": {"program": "rinsing_dehydration"},
                        "shirt": {"program": "fast_wash_60"},
                        "silk": {"program": "silk"},
                        "single_dehytration": {"program": "single_dehytration"},
                        "single_drying": {"program": "single_drying"},
                        "sport_clothes": {"program": "sport_clothes"},
                        "spring_autumn_wash": {"program": "spring_autumn_wash"},
                        "ssp": {"program": "water_ssp"},
                        "steam_sterilize_wash": {"program": "steam_sterilize_wash"},
                        "steep": {"program": "water_steep"},
                        "summer_wash": {"program": "summer_wash"},
                        "underwear": {"program": "water_underwear"},
                        "winter_wash": {"program": "winter_wash"},
                        "wool": {"program": "green_wool"}
                    }
                },
                "dehydration_speed": {
                    "options": {
                        "no_spin": {"dehydration_speed": "0"},
                        "400rpm": {"dehydration_speed": "400"},
                        "600rpm": {"dehydration_speed": "600"},
                        "800rpm": {"dehydration_speed": "800"},
                        "1000rpm": {"dehydration_speed": "1000"},
                        "1200rpm": {"dehydration_speed": "1200"},
                        "1400rpm": {"dehydration_speed": "1400"}
                    }
                },
                "soak_count": {
                    "options": {
                        "1_time": {"soak_count": "1"},
                        "2_times": {"soak_count": "2"},
                        "3_times": {"soak_count": "3"},
                        "4_times": {"soak_count": "4"}
                    }
                },
                "water_level": {
                    "options": {
                        "auto": {"water_level": "auto"},
                        "l1": {"water_level": "low"},
                        "l2": {"water_level": "mid"},
                        "l3": {"water_level": "high"},
                        "l4": {"water_level": "4"}
                    }
                },
                "detergent": {
                    "options": {
                        "smart": {"detergent": "4"},
                        "off": {"detergent": "0"},
                        "l1": {"detergent": "1"},
                        "l2": {"detergent": "2"},
                        "l3": {"detergent": "3"},
                        "l4": {"detergent": "5"}
                    }
                },
                "temperature": {
                    "options": {
                        "cold_water": {"temperature": "0"},
                        "20c": {"temperature": "20"},
                        "30c": {"temperature": "30"},
                        "40c": {"temperature": "40"},
                        "60c": {"temperature": "60"},
                        "95c": {"temperature": "95"}
                    }
                },
                "stains": {
                    "options": {
                        "off": {"stains": "0"},
                        "sauce": {"stains": "83"},
                        "fruit": {"stains": "85"},
                        "makeup": {"stains": "84"}
                    }
                },
                "dryer": {
                    "options": {
                        "off": {"dryer": "0"},
                        "low_temp_dry": {"dryer": "3"},
                        "high_temp_dry": {"dryer": "1"},
                        "30_min": {"dryer": "4"},
                        "60_min": {"dryer": "5"},
                        "90_min": {"dryer": "6"},
                        "120_min": {"dryer": "7"},
                        "180_min": {"dryer": "11"}
                    }
                },
                "fresh_air_time": {
                    "options": {
                        "2_hours": {"fresh_air_time": 2},
                        "4_hours": {"fresh_air_time": 4},
                        "6_hours": {"fresh_air_time": 6},
                        "8_hours": {"fresh_air_time": 8}
                    },
                    "command": {"protocol_v": 2}
                }
            },
            Platform.BINARY_SENSOR: {
                "door_opened": {
                    "device_class": BinarySensorDeviceClass.OPENING,
                },
                "detergent_lack": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "bucket_water_overheating": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "down_light": {
                    "device_class": BinarySensorDeviceClass.OPENING
                }
            },
            Platform.SENSOR: {
                "running_status": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "remain_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "progress": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "error_code": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "wash_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "dehydration_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "water_consumption_once": {
                    "device_class": SensorDeviceClass.VOLUME,
                    "unit_of_measurement": UnitOfVolume.LITERS,
                    "state_class": SensorStateClass.TOTAL,
                    "suggested_display_precision": 1
                },
                "power_consumption_once": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": "kWh",
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 3
                }
            }
        }
    },
    "tg10ve40": { # sn8: "38133671"
        "rationale": ["off", "on"],
        "calculate": {
            "get": [
                {
                    "lvalue": "[power_consumption_once]",
                    "rvalue": "float([power_consumption] / 1000.0)"
                },
                {
                    "lvalue": "[water_consumption_once]",
                    "rvalue": "float([water_consumption] / 10.0)"
                },
            ],
        },
        "entities": {
            Platform.LOCK: {
                "lock": {
                    "translation_key": "child_lock"
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"],
                },
                "nightly": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "wind_dispel": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["0", "1"]
                },
                "cycle_memory": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "command": {"protocol_v": 2}
                }
            },
            Platform.SELECT: {
                "mode": {
                    "options": {
                        "normal": {"mode": "normal"},
                        "factory_test": {"mode": "factory_test"},
                        "service": {"mode": "service"},
                        "normal_continus": {"mode": "normal_continus"}
                    }
                },
                "program": {
                    "options": {
                        "baby_clothes": {"program": "water_cotton"},
                        "big": {"program": "big"},
                        "clean_stains": {"program": "clean_stains"},
                        "cold_wash": {"program": "water_cold_wash"},
                        "cotton": {"program": "new_water_cotton"},
                        "deep_ssp": {"program": 163},
                        "down_jacket": {"program": "down_jacket"},
                        "enzyme": {"program": "enzyme"},
                        "fast_wash": {"program": "fast_wash"},
                        "fast_wash_30": {"program": "fast_wash_30"},
                        "fiber": {"program": "water_fiber"},
                        "intelligent": {"program": "water_intelligent"},
                        "jacket": {"program": "jacket"},
                        "jean": {"program": "jean"},
                        "mixed_wash": {"program": "water_mixed_wash"},
                        "new_clothes_wash": {"program": "new_clothes_wash"},
                        "outdoor": {"program": "water_outdoor"},
                        "remove_mite_wash": {"program": "water_remove_mite_wash"},
                        "rinsing_dehydration": {"program": "rinsing_dehydration"},
                        "shirt": {"program": "fast_wash_60"},
                        "silk": {"program": "silk"},
                        "single_dehytration": {"program": "single_dehytration"},
                        "sport_clothes": {"program": "sport_clothes"},
                        "spring_autumn_wash": {"program": "spring_autumn_wash"},
                        "ssp": {"program": "water_ssp"},
                        "steam_sterilize_wash": {"program": "steam_sterilize_wash"},
                        "steep": {"program": "water_steep"},
                        "summer_wash": {"program": "summer_wash"},
                        "underwear": {"program": "water_underwear"},
                        "winter_wash": {"program": "winter_wash"},
                        "wool": {"program": "green_wool"}
                    }
                },
                "dehydration_speed": {
                    "options": {
                        "no_spin": {"dehydration_speed": "0"},
                        "400rpm": {"dehydration_speed": "400"},
                        "600rpm": {"dehydration_speed": "600"},
                        "800rpm": {"dehydration_speed": "800"},
                        "1000rpm": {"dehydration_speed": "1000"},
                        "1200rpm": {"dehydration_speed": "1200"},
                        "1400rpm": {"dehydration_speed": "1400"}
                    }
                },
                "soak_count": {
                    "options": {
                        "1_time": {"soak_count": "1"},
                        "2_times": {"soak_count": "2"},
                        "3_times": {"soak_count": "3"},
                        "4_times": {"soak_count": "4"}
                    }
                },
                "water_level": {
                    "options": {
                        "auto": {"water_level": "auto"},
                        "l1": {"water_level": "low"},
                        "l2": {"water_level": "mid"},
                        "l3": {"water_level": "high"},
                        "l4": {"water_level": "4"}
                    }
                },
                "detergent": {
                    "options": {
                        "smart": {"detergent": "4"},
                        "off": {"detergent": "0"},
                        "l1": {"detergent": "1"},
                        "l2": {"detergent": "2"},
                        "l3": {"detergent": "3"},
                        "l4": {"detergent": "5"}
                    }
                },
                "temperature": {
                    "options": {
                        "cold_water": {"temperature": "0"},
                        "20c": {"temperature": "20"},
                        "30c": {"temperature": "30"},
                        "40c": {"temperature": "40"},
                        "60c": {"temperature": "60"},
                        "95c": {"temperature": "95"}
                    }
                },
                "stains": {
                    "options": {
                        "off": {"stains": "0"},
                        "sauce": {"stains": "83"},
                        "fruit": {"stains": "85"},
                        "makeup": {"stains": "84"}
                    }
                },
                "fresh_air_time": {
                    "options": {
                        "2_hours": {"fresh_air_time": 2},
                        "4_hours": {"fresh_air_time": 4},
                        "6_hours": {"fresh_air_time": 6},
                        "8_hours": {"fresh_air_time": 8}
                    },
                    "command": {"protocol_v": 2}
                }
            },
            Platform.BINARY_SENSOR: {
                "door_opened": {
                    "device_class": BinarySensorDeviceClass.OPENING,
                },
                "detergent_lack": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "bucket_water_overheating": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "down_light": {
                    "device_class": BinarySensorDeviceClass.OPENING
                }
            },
            Platform.SENSOR: {
                "running_status": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "remain_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "progress": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "error_code": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "wash_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "dehydration_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "water_consumption_once": {
                    "device_class": SensorDeviceClass.VOLUME,
                    "unit_of_measurement": UnitOfVolume.LITERS,
                    "state_class": SensorStateClass.TOTAL,
                    "suggested_display_precision": 1
                },
                "power_consumption_once": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": "kWh",
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 3
                }
            }
        }
    },
    "38133671": {
        "rationale": ["off", "on"],
        "calculate": {
            "get": [
                {
                    "lvalue": "[power_consumption_once]",
                    "rvalue": "float([power_consumption] / 1000.0)"
                },
                {
                    "lvalue": "[water_consumption_once]",
                    "rvalue": "float([water_consumption] / 10.0)"
                },
            ],
        },
        "entities": {
            Platform.LOCK: {
                "lock": {
                    "translation_key": "child_lock"
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"],
                },
                "nightly": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "wind_dispel": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["0", "1"]
                },
                "cycle_memory": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "command": {"protocol_v": 2}
                }
            },
            Platform.SELECT: {
                "mode": {
                    "options": {
                        "normal": {"mode": "normal"},
                        "factory_test": {"mode": "factory_test"},
                        "service": {"mode": "service"},
                        "normal_continus": {"mode": "normal_continus"}
                    }
                },
                "program": {
                    "options": {
                        "air_wash": {"program": "air_wash"},
                        "baby_clothes": {"program": "water_cotton"},
                        "big": {"program": "big"},
                        "clean_stains": {"program": "clean_stains"},
                        "cold_wash": {"program": "water_cold_wash"},
                        "cotton": {"program": "new_water_cotton"},
                        "deep_ssp": {"program": 163},
                        "down_jacket": {"program": "down_jacket"},
                        "enzyme": {"program": "enzyme"},
                        "fast_wash": {"program": "fast_wash"},
                        "fast_wash_30": {"program": "fast_wash_30"},
                        "fiber": {"program": "water_fiber"},
                        "intelligent": {"program": "water_intelligent"},
                        "jacket": {"program": "jacket"},
                        "jean": {"program": "jean"},
                        "mixed_wash": {"program": "water_mixed_wash"},
                        "new_clothes_wash": {"program": "new_clothes_wash"},
                        "outdoor": {"program": "water_outdoor"},
                        "remove_mite_wash": {"program": "water_remove_mite_wash"},
                        "rinsing_dehydration": {"program": "rinsing_dehydration"},
                        "shirt": {"program": "fast_wash_60"},
                        "silk": {"program": "silk"},
                        "single_dehytration": {"program": "single_dehytration"},
                        "single_drying": {"program": "single_drying"},
                        "sport_clothes": {"program": "sport_clothes"},
                        "spring_autumn_wash": {"program": "spring_autumn_wash"},
                        "ssp": {"program": "water_ssp"},
                        "steam_sterilize_wash": {"program": "steam_sterilize_wash"},
                        "steep": {"program": "water_steep"},
                        "summer_wash": {"program": "summer_wash"},
                        "underwear": {"program": "water_underwear"},
                        "winter_wash": {"program": "winter_wash"},
                        "wool": {"program": "green_wool"}
                    }
                },
                "dehydration_speed": {
                    "options": {
                        "no_spin": {"dehydration_speed": "0"},
                        "400rpm": {"dehydration_speed": "400"},
                        "600rpm": {"dehydration_speed": "600"},
                        "800rpm": {"dehydration_speed": "800"},
                        "1000rpm": {"dehydration_speed": "1000"},
                        "1200rpm": {"dehydration_speed": "1200"},
                        "1400rpm": {"dehydration_speed": "1400"}
                    }
                },
                "soak_count": {
                    "options": {
                        "1_time": {"soak_count": "1"},
                        "2_times": {"soak_count": "2"},
                        "3_times": {"soak_count": "3"},
                        "4_times": {"soak_count": "4"}
                    }
                },
                "water_level": {
                    "options": {
                        "auto": {"water_level": "auto"},
                        "l1": {"water_level": "low"},
                        "l2": {"water_level": "mid"},
                        "l3": {"water_level": "high"},
                        "l4": {"water_level": "4"}
                    }
                },
                "detergent": {
                    "options": {
                        "smart": {"detergent": "4"},
                        "off": {"detergent": "0"},
                        "l1": {"detergent": "1"},
                        "l2": {"detergent": "2"},
                        "l3": {"detergent": "3"},
                        "l4": {"detergent": "5"}
                    }
                },
                "temperature": {
                    "options": {
                        "cold_water": {"temperature": "0"},
                        "20c": {"temperature": "20"},
                        "30c": {"temperature": "30"},
                        "40c": {"temperature": "40"},
                        "60c": {"temperature": "60"},
                        "95c": {"temperature": "95"}
                    }
                },
                "stains": {
                    "options": {
                        "off": {"stains": "0"},
                        "sauce": {"stains": "83"},
                        "fruit": {"stains": "85"},
                        "makeup": {"stains": "84"}
                    }
                },
                "dryer": {
                    "options": {
                        "off": {"dryer": "0"},
                        "low_temp_dry": {"dryer": "3"},
                        "high_temp_dry": {"dryer": "1"},
                        "30_min": {"dryer": "4"},
                        "60_min": {"dryer": "5"},
                        "90_min": {"dryer": "6"},
                        "120_min": {"dryer": "7"},
                        "180_min": {"dryer": "11"}
                    }
                },
                "fresh_air_time": {
                    "options": {
                        "2_hours": {"fresh_air_time": 2},
                        "4_hours": {"fresh_air_time": 4},
                        "6_hours": {"fresh_air_time": 6},
                        "8_hours": {"fresh_air_time": 8}
                    },
                    "command": {"protocol_v": 2}
                }
            },
            Platform.BINARY_SENSOR: {
                "door_opened": {
                    "device_class": BinarySensorDeviceClass.OPENING,
                },
                "detergent_lack": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "bucket_water_overheating": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "down_light": {
                    "device_class": BinarySensorDeviceClass.OPENING
                }
            },
            Platform.SENSOR: {
                "running_status": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "remain_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "progress": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "error_code": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "wash_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "dehydration_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "water_consumption_once": {
                    "device_class": SensorDeviceClass.VOLUME,
                    "unit_of_measurement": UnitOfVolume.LITERS,
                    "state_class": SensorStateClass.TOTAL,
                    "suggested_display_precision": 1
                },
                "power_consumption_once": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": "kWh",
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 3
                }
            }
        }
    },
    "38136146": {
        "rationale": ["off", "on"],
        "calculate": {
            "get": [
                {
                    "lvalue": "[power_consumption_once]",
                    "rvalue": "float([power_consumption] / 1000.0)"
                },
                {
                    "lvalue": "[water_consumption_once]",
                    "rvalue": "float([water_consumption] / 10.0)"
                },
            ],
        },
        "entities": {
            Platform.LOCK: {
                "lock": {
                    "translation_key": "child_lock"
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"],
                },
                "nightly": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "steam_wash": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "wind_dispel": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["0", "1"]
                },
                "cycle_memory": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "command": {"protocol_v": 2}
                }
            },
            Platform.SELECT: {
                "mode": {
                    "options": {
                        "normal": {"mode": "normal"},
                        "factory_test": {"mode": "factory_test"},
                        "service": {"mode": "service"},
                        "normal_continus": {"mode": "normal_continus"}
                    }
                },
                "program": {
                    "options": {
                        "baby_clothes": {"program": "water_cotton"},
                        "big": {"program": "big"},
                        "clean_stains": {"program": "clean_stains"},
                        "cold_wash": {"program": "water_cold_wash"},
                        "cotton": {"program": "new_water_cotton"},
                        "deep_tub_clean": {"program": 163},
                        "down_jacket": {"program": "down_jacket"},
                        "enzyme": {"program": "enzyme"},
                        "fiber": {"program": "water_fiber"},
                        "high_temp_wash": {"program": "steam_sterilize_wash"},
                        "intelligent": {"program": "water_intelligent"},
                        "jacket_wash": {"program": "jacket"},
                        "jean": {"program": "jean"},
                        "mixed_wash": {"program": "water_mixed_wash"},
                        "new_clothes_wash": {"program": "new_clothes_wash"},
                        "quick_wash": {"program": "fast_wash"},
                        "remove_mite_wash": {"program": "water_remove_mite_wash"},
                        "rinsing_dehydration": {"program": "rinsing_dehydration"},
                        "shirt": {"program": "fast_wash_60"},
                        "silk": {"program": "silk"},
                        "single_dehytration": {"program": "single_dehytration"},
                        "single_drying": {"program": "single_drying"},
                        "soak_stain": {"program": "water_steep"},
                        "sport_clothes": {"program": "sport_clothes"},
                        "spring_autumn_wash": {"program": "spring_autumn_wash"},
                        "ssp": {"program": "water_ssp"},
                        "summer_wash": {"program": "summer_wash"},
                        "underwear": {"program": "water_underwear"},
                        "wash_drying_60": {"program": "wash_drying_60"},
                        "winter_wash": {"program": "winter_wash"},
                        "wool": {"program": "green_wool"},
                        "yoga_clothes": {"program": 147}
                    }
                },
                "dehydration_speed": {
                    "options": {
                        "no_spin": {"dehydration_speed": "0"},
                        "400rpm": {"dehydration_speed": "400"},
                        "600rpm": {"dehydration_speed": "600"},
                        "800rpm": {"dehydration_speed": "800"},
                        "1000rpm": {"dehydration_speed": "1000"},
                        "1200rpm": {"dehydration_speed": "1200"},
                        "1400rpm": {"dehydration_speed": "1400"}
                    }
                },
                "soak_count": {
                    "options": {
                        "1_time": {"soak_count": "1"},
                        "2_times": {"soak_count": "2"},
                        "3_times": {"soak_count": "3"},
                        "4_times": {"soak_count": "4"}
                    }
                },
                "water_level": {
                    "options": {
                        "auto": {"water_level": "auto"},
                        "l1": {"water_level": "low"},
                        "l2": {"water_level": "mid"},
                        "l3": {"water_level": "high"},
                        "l4": {"water_level": "4"}
                    }
                },
                "detergent": {
                    "options": {
                        "smart": {"detergent": "4"},
                        "off": {"detergent": "0"},
                        "l1": {"detergent": "1"},
                        "l2": {"detergent": "2"},
                        "l3": {"detergent": "3"},
                        "l4": {"detergent": "5"}
                    }
                },
                "softener": {
                    "options": {
                        "off": {"softener": "0"},
                        "auto": {"softener": "1"},
                        "l1": {"softener": "2"},
                        "l2": {"softener": "3"},
                        "l3": {"softener": "4"},
                        "l4": {"softener": "5"}
                    }
                },
                "dehydration_time": {
                    "options": {
                        "8_mins": {"dehydration_time": 0},
                        "9_mins": {"dehydration_time": 1},
                        "10_mins": {"dehydration_time": 2},
                        "11_mins": {"dehydration_time": 3},
                        "12_mins": {"dehydration_time": 4}
                    }
                },
                "wash_time": {
                    "options": {
                        "l1": {"wash_time": 0},
                        "l2": {"wash_time": 1},
                        "l3": {"wash_time": 2},
                        "l4": {"wash_time": 3},
                        "l5": {"wash_time": 4}
                    }
                },
                "temperature": {
                    "options": {
                        "cold_water": {"temperature": "0"},
                        "20c": {"temperature": "20"},
                        "30c": {"temperature": "30"},
                        "40c": {"temperature": "40"},
                        "60c": {"temperature": "60"},
                        "95c": {"temperature": "95"}
                    }
                },
                "stains": {
                    "options": {
                        "off": {"stains": "0"},
                        "sauce": {"stains": "83"},
                        "fruit": {"stains": "85"},
                        "makeup": {"stains": "84"}
                    }
                },
                "dryer": {
                    "options": {
                        "off": {"dryer": "0"},
                        "low_temp_dry": {"dryer": "3"},
                        "high_temp_dry": {"dryer": "1"},
                        "30_min": {"dryer": "4"},
                        "60_min": {"dryer": "5"},
                        "90_min": {"dryer": "6"},
                        "120_min": {"dryer": "7"},
                        "180_min": {"dryer": "11"}
                    }
                },
                "fresh_air_time": {
                    "options": {
                        "2_hours": {"fresh_air_time": 2},
                        "4_hours": {"fresh_air_time": 4},
                        "6_hours": {"fresh_air_time": 6},
                        "8_hours": {"fresh_air_time": 8}
                    },
                    "command": {"protocol_v": 2}
                }
            },
            Platform.BINARY_SENSOR: {
                "door_opened": {
                    "device_class": BinarySensorDeviceClass.OPENING,
                },
                "detergent_lack": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "softener_lack": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "bucket_water_overheating": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "down_light": {
                    "device_class": BinarySensorDeviceClass.OPENING
                }
            },
            Platform.SENSOR: {
                "running_status": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "remain_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "progress": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "error_code": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "wash_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "dehydration_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "water_consumption_once": {
                    "device_class": SensorDeviceClass.VOLUME,
                    "unit_of_measurement": UnitOfVolume.LITERS,
                    "state_class": SensorStateClass.TOTAL,
                    "suggested_display_precision": 1
                },
                "power_consumption_once": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": "kWh",
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 3
                }
            }
        }
    },
    "tg10ek60": {
        "rationale": ["off", "on"],
        "calculate": {
            "get": [
                {
                    "lvalue": "[power_consumption_once]",
                    "rvalue": "float([power_consumption] / 1000.0)"
                },
                {
                    "lvalue": "[water_consumption_once]",
                    "rvalue": "float([water_consumption] / 10.0)"
                },
            ],
        },
        "entities": {
            Platform.LOCK: {
                "lock": {
                    "translation_key": "child_lock"
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"],
                },
                "nightly": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "steam_wash": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "wind_dispel": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["0", "1"]
                },
                "cycle_memory": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "command": {"protocol_v": 2}
                }
            },
            Platform.SELECT: {
                "mode": {
                    "options": {
                        "normal": {"mode": "normal"},
                        "factory_test": {"mode": "factory_test"},
                        "service": {"mode": "service"},
                        "normal_continus": {"mode": "normal_continus"}
                    }
                },
                "program": {
                    "options": {
                        "baby_clothes": {"program": "water_cotton"},
                        "big": {"program": "big"},
                        "clean_stains": {"program": "clean_stains"},
                        "cold_wash": {"program": "water_cold_wash"},
                        "cotton": {"program": "new_water_cotton"},
                        "deep_tub_clean": {"program": 163},
                        "down_jacket": {"program": "down_jacket"},
                        "enzyme": {"program": "enzyme"},
                        "fiber": {"program": "water_fiber"},
                        "high_temp_wash": {"program": "steam_sterilize_wash"},
                        "intelligent": {"program": "water_intelligent"},
                        "jacket_wash": {"program": "jacket"},
                        "jean": {"program": "jean"},
                        "mixed_wash": {"program": "water_mixed_wash"},
                        "new_clothes_wash": {"program": "new_clothes_wash"},
                        "quick_wash": {"program": "fast_wash"},
                        "remove_mite_wash": {"program": "water_remove_mite_wash"},
                        "rinsing_dehydration": {"program": "rinsing_dehydration"},
                        "shirt": {"program": "fast_wash_60"},
                        "silk": {"program": "silk"},
                        "single_dehytration": {"program": "single_dehytration"},
                        "soak_stain": {"program": "water_steep"},
                        "sport_clothes": {"program": "sport_clothes"},
                        "spring_autumn_wash": {"program": "spring_autumn_wash"},
                        "ssp": {"program": "water_ssp"},
                        "summer_wash": {"program": "summer_wash"},
                        "underwear": {"program": "water_underwear"},
                        "winter_wash": {"program": "winter_wash"},
                        "wool": {"program": "green_wool"},
                        "yoga_clothes": {"program": 147}
                    }
                },
                "dehydration_speed": {
                    "options": {
                        "no_spin": {"dehydration_speed": "0"},
                        "400rpm": {"dehydration_speed": "400"},
                        "600rpm": {"dehydration_speed": "600"},
                        "800rpm": {"dehydration_speed": "800"},
                        "1000rpm": {"dehydration_speed": "1000"},
                        "1200rpm": {"dehydration_speed": "1200"},
                        "1400rpm": {"dehydration_speed": "1400"}
                    }
                },
                "soak_count": {
                    "options": {
                        "1_time": {"soak_count": "1"},
                        "2_times": {"soak_count": "2"},
                        "3_times": {"soak_count": "3"},
                        "4_times": {"soak_count": "4"}
                    }
                },
                "water_level": {
                    "options": {
                        "auto": {"water_level": "auto"},
                        "l1": {"water_level": "low"},
                        "l2": {"water_level": "mid"},
                        "l3": {"water_level": "high"},
                        "l4": {"water_level": "4"}
                    }
                },
                "detergent": {
                    "options": {
                        "smart": {"detergent": "4"},
                        "off": {"detergent": "0"},
                        "l1": {"detergent": "1"},
                        "l2": {"detergent": "2"},
                        "l3": {"detergent": "3"},
                        "l4": {"detergent": "5"}
                    }
                },
                "softener": {
                    "options": {
                        "off": {"softener": "0"},
                        "auto": {"softener": "1"},
                        "l1": {"softener": "2"},
                        "l2": {"softener": "3"},
                        "l3": {"softener": "4"},
                        "l4": {"softener": "5"}
                    }
                },
                "dehydration_time": {
                    "options": {
                        "8_mins": {"dehydration_time": 0},
                        "9_mins": {"dehydration_time": 1},
                        "10_mins": {"dehydration_time": 2},
                        "11_mins": {"dehydration_time": 3},
                        "12_mins": {"dehydration_time": 4}
                    }
                },
                "wash_time": {
                    "options": {
                        "l1": {"wash_time": 0},
                        "l2": {"wash_time": 1},
                        "l3": {"wash_time": 2},
                        "l4": {"wash_time": 3},
                        "l5": {"wash_time": 4}
                    }
                },
                "temperature": {
                    "options": {
                        "cold_water": {"temperature": "0"},
                        "20c": {"temperature": "20"},
                        "30c": {"temperature": "30"},
                        "40c": {"temperature": "40"},
                        "60c": {"temperature": "60"},
                        "95c": {"temperature": "95"}
                    }
                },
                "stains": {
                    "options": {
                        "off": {"stains": "0"},
                        "sauce": {"stains": "83"},
                        "fruit": {"stains": "85"},
                        "makeup": {"stains": "84"}
                    }
                },
                "fresh_air_time": {
                    "options": {
                        "2_hours": {"fresh_air_time": 2},
                        "4_hours": {"fresh_air_time": 4},
                        "6_hours": {"fresh_air_time": 6},
                        "8_hours": {"fresh_air_time": 8}
                    },
                    "command": {"protocol_v": 2}
                }
            },
            Platform.BINARY_SENSOR: {
                "door_opened": {
                    "device_class": BinarySensorDeviceClass.OPENING,
                },
                "detergent_lack": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "softener_lack": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "bucket_water_overheating": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "down_light": {
                    "device_class": BinarySensorDeviceClass.OPENING
                }
            },
            Platform.SENSOR: {
                "running_status": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "remain_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "progress": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "error_code": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "wash_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "dehydration_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "water_consumption_once": {
                    "device_class": SensorDeviceClass.VOLUME,
                    "unit_of_measurement": UnitOfVolume.LITERS,
                    "state_class": SensorStateClass.TOTAL,
                    "suggested_display_precision": 1
                },
                "power_consumption_once": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": "kWh",
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 3
                }
            }
        }
    },
    "38136164": {
        "rationale": ["off", "on"],
        "calculate": {
            "get": [
                {
                    "lvalue": "[power_consumption_once]",
                    "rvalue": "float([power_consumption] / 1000.0)"
                },
                {
                    "lvalue": "[water_consumption_once]",
                    "rvalue": "float([water_consumption] / 10.0)"
                },
            ],
        },
        "entities": {
            Platform.LOCK: {
                "lock": {
                    "translation_key": "child_lock"
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"],
                },
                "nightly": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "steam_wash": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "wind_dispel": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["0", "1"]
                },
                "cycle_memory": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "command": {"protocol_v": 2}
                }
            },
            Platform.SELECT: {
                "mode": {
                    "options": {
                        "normal": {"mode": "normal"},
                        "factory_test": {"mode": "factory_test"},
                        "service": {"mode": "service"},
                        "normal_continus": {"mode": "normal_continus"}
                    }
                },
                "program": {
                    "options": {
                        "air_wash": {"program": "air_wash"},
                        "baby_clothes": {"program": "water_cotton"},
                        "big": {"program": "big"},
                        "clean_stains": {"program": "clean_stains"},
                        "cold_wash": {"program": "water_cold_wash"},
                        "cotton": {"program": "new_water_cotton"},
                        "deep_ssp": {"program": 163},
                        "down_jacket": {"program": "down_jacket"},
                        "enzyme": {"program": "enzyme"},
                        "fast_wash": {"program": "fast_wash"},
                        "fast_wash_30": {"program": "fast_wash_30"},
                        "fiber": {"program": "water_fiber"},
                        "high_temp_wash": {"program": "steam_sterilize_wash"},
                        "intelligent": {"program": "water_intelligent"},
                        "jacket": {"program": "jacket"},
                        "jean": {"program": "jean"},
                        "mixed_wash": {"program": "water_mixed_wash"},
                        "new_clothes_wash": {"program": "new_clothes_wash"},
                        "remove_mite_wash": {"program": "water_remove_mite_wash"},
                        "rinsing_dehydration": {"program": "rinsing_dehydration"},
                        "shirt": {"program": "fast_wash_60"},
                        "silk": {"program": "silk"},
                        "single_dehytration": {"program": "single_dehytration"},
                        "single_drying": {"program": "single_drying"},
                        "sport_clothes": {"program": "sport_clothes"},
                        "spring_autumn_wash": {"program": "spring_autumn_wash"},
                        "ssp": {"program": "water_ssp"},
                        "steep": {"program": "water_steep"},
                        "summer_wash": {"program": "summer_wash"},
                        "underwear": {"program": "water_underwear"},
                        "wash_drying_60": {"program": "wash_drying_60"},
                        "wool": {"program": "green_wool"},
                        "winter_wash": {"program": "winter_wash"},
                        "yoga_clothes": {"program": 147}
                    }
                },
                "dehydration_speed": {
                    "options": {
                        "no_spin": {"dehydration_speed": "0"},
                        "400rpm": {"dehydration_speed": "400"},
                        "600rpm": {"dehydration_speed": "600"},
                        "800rpm": {"dehydration_speed": "800"},
                        "1000rpm": {"dehydration_speed": "1000"},
                        "1200rpm": {"dehydration_speed": "1200"},
                        "1400rpm": {"dehydration_speed": "1400"}
                    }
                },
                "soak_count": {
                    "options": {
                        "1_time": {"soak_count": "1"},
                        "2_times": {"soak_count": "2"},
                        "3_times": {"soak_count": "3"},
                        "4_times": {"soak_count": "4"}
                    }
                },
                "water_level": {
                    "options": {
                        "auto": {"water_level": "auto"},
                        "l1": {"water_level": "low"},
                        "l2": {"water_level": "mid"},
                        "l3": {"water_level": "high"},
                        "l4": {"water_level": "4"}
                    }
                },
                "detergent": {
                    "options": {
                        "smart": {"detergent": "4"},
                        "off": {"detergent": "0"},
                        "l1": {"detergent": "1"},
                        "l2": {"detergent": "2"},
                        "l3": {"detergent": "3"},
                        "l4": {"detergent": "5"}
                    }
                },
                "softener": {
                    "options": {
                        "off": {"softener": "0"},
                        "auto": {"softener": "1"},
                        "l1": {"softener": "2"},
                        "l2": {"softener": "3"},
                        "l3": {"softener": "4"},
                        "l4": {"softener": "5"}
                    }
                },
                "dehydration_time": {
                    "options": {
                        "8_mins": {"dehydration_time": 0},
                        "9_mins": {"dehydration_time": 1},
                        "10_mins": {"dehydration_time": 2},
                        "11_mins": {"dehydration_time": 3},
                        "12_mins": {"dehydration_time": 4}
                    }
                },
                "wash_time": {
                    "options": {
                        "l1": {"wash_time": 0},
                        "l2": {"wash_time": 1},
                        "l3": {"wash_time": 2},
                        "l4": {"wash_time": 3},
                        "l5": {"wash_time": 4}
                    }
                },
                "temperature": {
                    "options": {
                        "cold_water": {"temperature": "0"},
                        "20c": {"temperature": "20"},
                        "30c": {"temperature": "30"},
                        "40c": {"temperature": "40"},
                        "60c": {"temperature": "60"},
                        "95c": {"temperature": "95"}
                    }
                },
                "stains": {
                    "options": {
                        "off": {"stains": "0"},
                        "sauce": {"stains": "83"},
                        "fruit": {"stains": "85"},
                        "makeup": {"stains": "84"}
                    }
                },
                "dryer": {
                    "options": {
                        "off": {"dryer": "0"},
                        "low_temp_dry": {"dryer": "3"},
                        "high_temp_dry": {"dryer": "1"},
                        "30_min": {"dryer": "4"},
                        "60_min": {"dryer": "5"},
                        "90_min": {"dryer": "6"},
                        "120_min": {"dryer": "7"},
                        "180_min": {"dryer": "11"}
                    }
                },
                "fresh_air_time": {
                    "options": {
                        "2_hours": {"fresh_air_time": 2},
                        "4_hours": {"fresh_air_time": 4},
                        "6_hours": {"fresh_air_time": 6},
                        "8_hours": {"fresh_air_time": 8}
                    },
                    "command": {"protocol_v": 2}
                }
            },
            Platform.BINARY_SENSOR: {
                "door_opened": {
                    "device_class": BinarySensorDeviceClass.OPENING,
                },
                "detergent_lack": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "softener_lack": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "bucket_water_overheating": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "down_light": {
                    "device_class": BinarySensorDeviceClass.OPENING
                }
            },
            Platform.SENSOR: {
                "running_status": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "remain_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "progress": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "error_code": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "wash_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "dehydration_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "water_consumption_once": {
                    "device_class": SensorDeviceClass.VOLUME,
                    "unit_of_measurement": UnitOfVolume.LITERS,
                    "state_class": SensorStateClass.TOTAL,
                    "suggested_display_precision": 1
                },
                "power_consumption_once": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": "kWh",
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 3
                }
            }
        }
    },
    "38124584": {
        "rationale": ["off", "on"],
        "calculate": {
            "get": [
                {
                    "lvalue": "[power_consumption_once]",
                    "rvalue": "float([power_consumption] / 1000.0)"
                },
                {
                    "lvalue": "[water_consumption_once]",
                    "rvalue": "float([water_consumption] / 10.0)"
                },
            ],
        },
        "entities": {
            Platform.LOCK: {
                "lock": {
                    "translation_key": "child_lock"
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"],
                },
                "ultraviolet_lamp": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["0", "1"]
                },
                "wind_dispel": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["0", "1"]
                },
                "cycle_memory": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "command": {"protocol_v": 2}
                }
            },
            Platform.SELECT: {
                "mode": {
                    "options": {
                        "normal": {"mode": "normal"},
                        "factory_test": {"mode": "factory_test"},
                        "service": {"mode": "service"},
                        "normal_continus": {"mode": "normal_continus"}
                    }
                },
                "program": {
                    "options": {
                        "big": {"program": "big"},
                        "down_jacket": {"program": "down_jacket"},
                        "eco": {"program": "eco"},
                        "fast_wash": {"program": "fast_wash"},
                        "jacket": {"program": "jacket"},
                        "mixed_wash": {"program": "water_mixed_wash"},
                        "rinsing_dehydration": {"program": "rinsing_dehydration"},
                        "single_dehytration": {"program": "single_dehytration"},
                        "steam_sterilize_wash": {"program": "steam_sterilize_wash"},
                        "baby_clothes": {"program": "baby_clothes"},
                        "fast_wash_30": {"program": "fast_wash_30"},
                        "intelligent": {"program": "intelligent"},
                        "shirt": {"program": "shirt"},
                        "remove_mite_wash": {"program": "remove_mite_wash"},
                        "ssp": {"program": "ssp"},
                        "steep": {"program": "steep"},
                        "underwear": {"program": "underwear"},
                        "wool": {"program": "wool"}
                    }
                },
                "dehydration_speed": {
                    "options": {
                        "no_spin": {"dehydration_speed": "0"},
                        "400rpm": {"dehydration_speed": "400"},
                        "600rpm": {"dehydration_speed": "600"},
                        "800rpm": {"dehydration_speed": "800"},
                        "1000rpm": {"dehydration_speed": "1000"},
                        "1200rpm": {"dehydration_speed": "1200"}
                    }
                },
                "soak_count": {
                    "options": {
                        "1_time": {"soak_count": "1"},
                        "2_times": {"soak_count": "2"},
                        "3_times": {"soak_count": "3"},
                        "4_times": {"soak_count": "4"}
                    }
                },
                "water_level": {
                    "options": {
                        "auto": {"water_level": "auto"},
                        "l1": {"water_level": "low"},
                        "l2": {"water_level": "mid"},
                        "l3": {"water_level": "high"},
                        "l4": {"water_level": "4"}
                    }
                },
                "detergent": {
                    "options": {
                        "smart": {"detergent": "4"},
                        "off": {"detergent": "0"},
                        "l1": {"detergent": "1"},
                        "l2": {"detergent": "2"},
                        "l3": {"detergent": "3"},
                        "l4": {"detergent": "5"}
                    }
                },
                "temperature": {
                    "options": {
                        "cold_water": {"temperature": "0"},
                        "20c": {"temperature": "20"},
                        "30c": {"temperature": "30"},
                        "40c": {"temperature": "40"},
                        "60c": {"temperature": "60"},
                        "95c": {"temperature": "95"}
                    }
                },
                "fresh_air_time": {
                    "options": {
                        "2_hours": {"fresh_air_time": 2},
                        "4_hours": {"fresh_air_time": 4},
                        "6_hours": {"fresh_air_time": 6},
                        "8_hours": {"fresh_air_time": 8}
                    },
                    "command": {"protocol_v": 2}
                }
            },
            Platform.BINARY_SENSOR: {
                "door_opened": {
                    "device_class": BinarySensorDeviceClass.OPENING,
                },
                "detergent_lack": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "down_light": {
                    "device_class": BinarySensorDeviceClass.OPENING
                }
            },
            Platform.SENSOR: {
                "running_status": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "remain_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "progress": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "error_code": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "wash_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "dehydration_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "water_consumption_once": {
                    "device_class": SensorDeviceClass.VOLUME,
                    "unit_of_measurement": UnitOfVolume.LITERS,
                    "state_class": SensorStateClass.TOTAL,
                    "suggested_display_precision": 1
                },
                "power_consumption_once": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": "kWh",
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 3
                }
            }
        }
    },
    "38132344": {
        "rationale": ["off", "on"],
        "calculate": {
            "get": [
                {
                    "lvalue": "[power_consumption_once]",
                    "rvalue": "float([power_consumption] / 1000.0)"
                },
                {
                    "lvalue": "[water_consumption_once]",
                    "rvalue": "float([water_consumption] / 10.0)"
                },
            ],
        },
        "entities": {
            Platform.LOCK: {
                "lock": {
                    "translation_key": "child_lock"
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"],
                },
                "nightly": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "steam_wash": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "microbubble": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1]
                },
                "wind_dispel": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["0", "1"]
                },
                "cycle_memory": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "command": {"protocol_v": 2}
                }
            },
            Platform.SELECT: {
                "mode": {
                    "options": {
                        "normal": {"mode": "normal"},
                        "factory_test": {"mode": "factory_test"},
                        "service": {"mode": "service"},
                        "normal_continus": {"mode": "normal_continus"}
                    }
                },
                "program": {
                    "options": {
                        "baby_clothes": {"program": "water_cotton"},
                        "big": {"program": "big"},
                        "clean_stains": {"program": "clean_stains"},
                        "cold_wash": {"program": "water_cold_wash"},
                        "cotton": {"program": "new_water_cotton"},
                        "deep_ssp": {"program": 163},
                        "down_jacket": {"program": "down_jacket"},
                        "enzyme": {"program": "enzyme"},
                        "fast_wash": {"program": "fast_wash"},
                        "fast_wash_30": {"program": "fast_wash_30"},
                        "fiber": {"program": "water_fiber"},
                        "jacket": {"program": "jacket"},
                        "jean": {"program": "jean"},
                        "mixed_wash": {"program": "water_mixed_wash"},
                        "new_clothes_wash": {"program": "new_clothes_wash"},
                        "outdoor": {"program": "water_outdoor"},
                        "remove_mite_wash": {"program": "water_remove_mite_wash"},
                        "rinsing_dehydration": {"program": "rinsing_dehydration"},
                        "shirt": {"program": "fast_wash_60"},
                        "silk": {"program": "silk"},
                        "single_dehytration": {"program": "single_dehytration"},
                        "sport_clothes": {"program": "sport_clothes"},
                        "spring_autumn_wash": {"program": "spring_autumn_wash"},
                        "ssp": {"program": "water_ssp"},
                        "sterilize_wash": {"program": "sterilize_wash"},
                        "steep": {"program": "water_steep"},
                        "summer_wash": {"program": "summer_wash"},
                        "super_clean": {"program": 80},
                        "underwear": {"program": "water_underwear"},
                        "winter_wash": {"program": "winter_wash"},
                        "wool": {"program": "green_wool"}
                    }
                },
                "dehydration_speed": {
                    "options": {
                        "no_spin": {"dehydration_speed": "0"},
                        "400rpm": {"dehydration_speed": "400"},
                        "600rpm": {"dehydration_speed": "600"},
                        "800rpm": {"dehydration_speed": "800"},
                        "1000rpm": {"dehydration_speed": "1000"},
                        "1200rpm": {"dehydration_speed": "1200"},
                        "1400rpm": {"dehydration_speed": "1400"}
                    }
                },
                "soak_count": {
                    "options": {
                        "1_time": {"soak_count": "1"},
                        "2_times": {"soak_count": "2"},
                        "3_times": {"soak_count": "3"},
                        "4_times": {"soak_count": "4"}
                    }
                },
                "water_level": {
                    "options": {
                        "auto": {"water_level": "auto"},
                        "l1": {"water_level": "low"},
                        "l2": {"water_level": "mid"},
                        "l3": {"water_level": "high"},
                        "l4": {"water_level": "4"}
                    }
                },
                "detergent": {
                    "options": {
                        "smart": {"detergent": "4"},
                        "off": {"detergent": "0"},
                        "l1": {"detergent": "1"},
                        "l2": {"detergent": "2"},
                        "l3": {"detergent": "3"},
                        "l4": {"detergent": "5"}
                    }
                },
                "temperature": {
                    "options": {
                        "cold_water": {"temperature": "0"},
                        "20c": {"temperature": "20"},
                        "30c": {"temperature": "30"},
                        "40c": {"temperature": "40"},
                        "60c": {"temperature": "60"},
                        "95c": {"temperature": "95"}
                    }
                },
                "stains": {
                    "options": {
                        "off": {"stains": "0"},
                        "sauce": {"stains": "83"},
                        "fruit": {"stains": "85"},
                        "makeup": {"stains": "84"}
                    }
                },
                "fresh_air_time": {
                    "options": {
                        "2_hours": {"fresh_air_time": 2},
                        "4_hours": {"fresh_air_time": 4},
                        "6_hours": {"fresh_air_time": 6},
                        "8_hours": {"fresh_air_time": 8}
                    },
                    "command": {"protocol_v": 2}
                }
            },
            Platform.BINARY_SENSOR: {
                "door_opened": {
                    "device_class": BinarySensorDeviceClass.OPENING,
                },
                "detergent_lack": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "bucket_water_overheating": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "down_light": {
                    "device_class": BinarySensorDeviceClass.OPENING
                }
            },
            Platform.SENSOR: {
                "running_status": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "remain_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "progress": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "error_code": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "wash_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "dehydration_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "water_consumption_once": {
                    "device_class": SensorDeviceClass.VOLUME,
                    "unit_of_measurement": UnitOfVolume.LITERS,
                    "state_class": SensorStateClass.TOTAL,
                    "suggested_display_precision": 1
                },
                "power_consumption_once": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": "kWh",
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 3
                }
            }
        }
    },
    "38124077": {
        "rationale": ["off", "on"],
        "calculate": {
            "get": [
                {
                    "lvalue": "[power_consumption_once]",
                    "rvalue": "float([power_consumption] / 1000.0)"
                },
                {
                    "lvalue": "[water_consumption_once]",
                    "rvalue": "float([water_consumption] / 10.0)"
                },
            ],
        },
        "entities": {
            Platform.LOCK: {
                "lock": {
                    "translation_key": "child_lock"
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"],
                },
                "ultraviolet_lamp": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["0", "1"]
                },
                "microbubble": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1]
                },
                "wind_dispel": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["0", "1"]
                },
                "cycle_memory": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "command": {"protocol_v": 2}
                }
            },
            Platform.SELECT: {
                "mode": {
                    "options": {
                        "normal": {"mode": "normal"},
                        "factory_test": {"mode": "factory_test"},
                        "service": {"mode": "service"},
                        "normal_continus": {"mode": "normal_continus"}
                    }
                },
                "program": {
                    "options": {
                        "fast_wash": {"program": "fast_wash"},
                        "mixed_wash": {"program": "water_mixed_wash"},
                        "single_dehytration": {"program": "single_dehytration"},
                        "rinsing_dehydration": {"program": "rinsing_dehydration"},
                        "down_jacket": {"program": "down_jacket"},
                        "big": {"program": "big"},
                        "cold_wash": {"program": "water_cold_wash"},
                        "wool": {"program": "wool"},
                        "remove_mite_wash": {"program": "water_remove_mite_wash"},
                        "ssp": {"program": "water_ssp"},
                        "intelligent": {"program": "water_intelligent"},
                        "steep": {"program": "water_steep"},
                        "fast_wash_30": {"program": "fast_wash_30"},
                        "cotton": {"program": "new_water_cotton"},
                        "baby_clothes": {"program": "water_cotton"},
                        "sterilize_wash": {"program": "sterilize_wash"},
                        "eco": {"program": "water_eco"},
                        "hanfu_spring_summer": {"program": "hanfu_spring_summer"},
                        "hanfu_autumn_winter": {"program": "hanfu_autumn_winter"}
                    }
                },
                "dehydration_speed": {
                    "options": {
                        "no_spin": {"dehydration_speed": "0"},
                        "400rpm": {"dehydration_speed": "400"},
                        "600rpm": {"dehydration_speed": "600"},
                        "800rpm": {"dehydration_speed": "800"},
                        "1000rpm": {"dehydration_speed": "1000"},
                        "1200rpm": {"dehydration_speed": "1200"}
                    }
                },
                "soak_count": {
                    "options": {
                        "1_time": {"soak_count": "1"},
                        "2_times": {"soak_count": "2"},
                        "3_times": {"soak_count": "3"},
                        "4_times": {"soak_count": "4"}
                    }
                },
                "water_level": {
                    "options": {
                        "auto": {"water_level": "auto"},
                        "l1": {"water_level": "low"},
                        "l2": {"water_level": "mid"},
                        "l3": {"water_level": "high"},
                        "l4": {"water_level": "4"}
                    }
                },
                "detergent": {
                    "options": {
                        "smart": {"detergent": "4"},
                        "off": {"detergent": "0"},
                        "l1": {"detergent": "1"},
                        "l2": {"detergent": "2"},
                        "l3": {"detergent": "3"},
                        "l4": {"detergent": "5"}
                    }
                },
                "softener": {
                    "options": {
                        "off": {"softener": "0"},
                        "auto": {"softener": "1"},
                        "l1": {"softener": "2"},
                        "l2": {"softener": "3"},
                        "l3": {"softener": "4"},
                        "l4": {"softener": "5"}
                    }
                },
                "temperature": {
                    "options": {
                        "cold_water": {"temperature": "0"},
                        "20c": {"temperature": "20"},
                        "30c": {"temperature": "30"},
                        "40c": {"temperature": "40"},
                        "60c": {"temperature": "60"},
                        "95c": {"temperature": "95"}
                    }
                },
                "fresh_air_time": {
                    "options": {
                        "2_hours": {"fresh_air_time": 2},
                        "4_hours": {"fresh_air_time": 4},
                        "6_hours": {"fresh_air_time": 6},
                        "8_hours": {"fresh_air_time": 8}
                    },
                    "command": {"protocol_v": 2}
                }
            },
            Platform.BINARY_SENSOR: {
                "door_opened": {
                    "device_class": BinarySensorDeviceClass.OPENING,
                },
                "detergent_lack": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "softener_lack": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "bucket_water_overheating": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "down_light": {
                    "device_class": BinarySensorDeviceClass.OPENING
                }
            },
            Platform.SENSOR: {
                "running_status": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "remain_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "progress": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "error_code": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "wash_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "dehydration_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "water_consumption_once": {
                    "device_class": SensorDeviceClass.VOLUME,
                    "unit_of_measurement": UnitOfVolume.LITERS,
                    "state_class": SensorStateClass.TOTAL,
                    "suggested_display_precision": 1
                },
                "power_consumption_once": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": "kWh",
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 3
                }
            }
        }
    },
    "38126314": {
        "rationale": ["off", "on"],
        "calculate": {
            "get": [
                {
                    "lvalue": "[power_consumption_once]",
                    "rvalue": "float([power_consumption] / 1000.0)"
                },
                {
                    "lvalue": "[water_consumption_once]",
                    "rvalue": "float([water_consumption] / 10.0)"
                },
            ],
        },
        "entities": {
            Platform.LOCK: {
                "lock": {
                    "translation_key": "child_lock"
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"],
                },
                "nightly": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "wind_dispel": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["0", "1"]
                },
                "cycle_memory": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "command": {"protocol_v": 2}
                }
            },
            Platform.SELECT: {
                "mode": {
                    "options": {
                        "normal": {"mode": "normal"},
                        "factory_test": {"mode": "factory_test"},
                        "service": {"mode": "service"},
                        "normal_continus": {"mode": "normal_continus"}
                    }
                },
                "program": {
                    "options": {
                        "big": {"program": "big"},
                        "down_jacket": {"program": "down_jacket"},
                        "fast_wash": {"program": "fast_wash"},
                        "fast_wash_30": {"program": "fast_wash_30"},
                        "mixed_wash": {"program": "mixed_wash"},
                        "rinsing_dehydration": {"program": "rinsing_dehydration"},
                        "single_dehytration": {"program": "single_dehytration"},
                        "wool": {"program": "wool"},
                        "water_eco": {"program": "water_eco"},
                        "water_intelligent": {"program": "water_intelligent"},
                        "new_water_cotton": {"program": "new_water_cotton"},
                        "water_steep": {"program": "water_steep"},
                        "water_cold_wash": {"program": "water_cold_wash"},
                        "water_cotton": {"program": "water_cotton"},
                        "water_remove_mite_wash": {"program": "water_remove_mite_wash"},
                        "sterilize_wash": {"program": "sterilize_wash"},
                        "water_ssp": {"program": "water_ssp"}
                    }
                },
                "dehydration_speed": {
                    "options": {
                        "no_spin": {"dehydration_speed": "0"},
                        "400rpm": {"dehydration_speed": "400"},
                        "600rpm": {"dehydration_speed": "600"},
                        "800rpm": {"dehydration_speed": "800"},
                        "1000rpm": {"dehydration_speed": "1000"},
                        "1200rpm": {"dehydration_speed": "1200"},
                        "1400rpm": {"dehydration_speed": "1400"}
                    }
                },
                "soak_count": {
                    "options": {
                        "1_time": {"soak_count": "1"},
                        "2_times": {"soak_count": "2"},
                        "3_times": {"soak_count": "3"},
                        "4_times": {"soak_count": "4"}
                    }
                },
                "water_level": {
                    "options": {
                        "auto": {"water_level": "auto"},
                        "l1": {"water_level": "low"},
                        "l2": {"water_level": "mid"},
                        "l3": {"water_level": "high"},
                        "l4": {"water_level": "4"}
                    }
                },
                "detergent": {
                    "options": {
                        "smart": {"detergent": "4"},
                        "off": {"detergent": "0"},
                        "l1": {"detergent": "1"},
                        "l2": {"detergent": "2"},
                        "l3": {"detergent": "3"},
                        "l4": {"detergent": "5"}
                    }
                },
                "temperature": {
                    "options": {
                        "cold_water": {"temperature": "0"},
                        "20c": {"temperature": "20"},
                        "30c": {"temperature": "30"},
                        "40c": {"temperature": "40"},
                        "60c": {"temperature": "60"},
                        "95c": {"temperature": "95"}
                    }
                },
                "stains": {
                    "options": {
                        "off": {"stains": "0"},
                        "sauce": {"stains": "83"},
                        "fruit": {"stains": "85"},
                        "makeup": {"stains": "84"}
                    }
                },
                "dryer": {
                    "options": {
                        "off": {"dryer": "0"},
                        "low_temp_dry": {"dryer": "3"},
                        "high_temp_dry": {"dryer": "1"},
                        "30_min": {"dryer": "4"},
                        "60_min": {"dryer": "5"},
                        "90_min": {"dryer": "6"},
                        "120_min": {"dryer": "7"},
                        "180_min": {"dryer": "11"}
                    }
                },
                "fresh_air_time": {
                    "options": {
                        "2_hours": {"fresh_air_time": 2},
                        "4_hours": {"fresh_air_time": 4},
                        "6_hours": {"fresh_air_time": 6},
                        "8_hours": {"fresh_air_time": 8}
                    },
                    "command": {"protocol_v": 2}
                }
            },
            Platform.BINARY_SENSOR: {
                "door_opened": {
                    "device_class": BinarySensorDeviceClass.OPENING,
                },
                "detergent_lack": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "bucket_water_overheating": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "down_light": {
                    "device_class": BinarySensorDeviceClass.OPENING
                }
            },
            Platform.SENSOR: {
                "running_status": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "remain_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "progress": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "error_code": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "wash_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "dehydration_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "water_consumption_once": {
                    "device_class": SensorDeviceClass.VOLUME,
                    "unit_of_measurement": UnitOfVolume.LITERS,
                    "state_class": SensorStateClass.TOTAL,
                    "suggested_display_precision": 1
                },
                "power_consumption_once": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": "kWh",
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 3
                }
            }
        }
    },
    "38129125": {
        "rationale": ["off", "on"],
        "calculate": {
            "get": [
                {
                    "lvalue": "[power_consumption_once]",
                    "rvalue": "float([power_consumption] / 1000.0)"
                },
                {
                    "lvalue": "[water_consumption_once]",
                    "rvalue": "float([water_consumption] / 10.0)"
                }
            ]
        },
        "entities": {
            Platform.LOCK: {
                "lock": {
                    "translation_key": "child_lock"
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH
                },
                "control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"]
                },
                "fresh_anion_switch": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "command": {"protocol_v": 2}
                },
                "add_rinse": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["0", "1"]
                },
                "silent": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["0", "1"]
                },
                "cycle_memory": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "command": {"protocol_v": 2}
                }
            },
            Platform.SELECT: {
                "program": {
                    "options": {
                        "fast_wash": {"program": "fast_wash"},
                        "single_dehytration": {"program": "single_dehytration"},
                        "rinsing_dehydration": {"program": "rinsing_dehydration"},
                        "fast_wash_30": {"program": "fast_wash_30"},
                        "down_jacket": {"program": "down_jacket"},
                        "wool": {"program": "wool"},
                        "remove_mite_wash": {"program": "remove_mite_wash"},
                        "jacket": {"program": "jacket"},
                        "bucket_self_clean": {"program": "tube_clean_all"},
                        "mixed_wash": {"program": "mixed_wash"},
                        "eco": {"program": "eco"},
                        "intelligent": {"program": "intelligent"},
                        "cotton": {"program": "cotton"},
                        "steep": {"program": "steep"},
                        "big": {"program": "big"},
                        "baby_clothes": {"program": "baby_clothes"},
                        "shirt": {"program": "shirt"},
                        "sterilize_wash": {"program": "sterilize_wash"},
                        "cold_wash": {"program": "cold_wash"}
                    }
                },
                "dehydration_speed": {
                    "options": {
                        "no_spin": {"dehydration_speed": "0"},
                        "400rpm": {"dehydration_speed": "400"},
                        "600rpm": {"dehydration_speed": "600"},
                        "800rpm": {"dehydration_speed": "800"},
                        "1000rpm": {"dehydration_speed": "1000"},
                        "1200rpm": {"dehydration_speed": "1200"},
                        "1400rpm": {"dehydration_speed": "1400"}
                    }
                },
                "soak_count": {
                    "options": {
                        "1_time": {"soak_count": "1"},
                        "2_times": {"soak_count": "2"},
                        "3_times": {"soak_count": "3"},
                        "4_times": {"soak_count": "4"}
                    }
                },
                "water_level": {
                    "options": {
                        "auto": {"water_level": "auto"},
                        "l1": {"water_level": "low"},
                        "l2": {"water_level": "mid"},
                        "l3": {"water_level": "high"},
                        "l4": {"water_level": "4"}
                    }
                },
                "detergent": {
                    "options": {
                        "smart": {"detergent": "4"},
                        "off": {"detergent": "0"},
                        "l1": {"detergent": "1"},
                        "l2": {"detergent": "2"},
                        "l3": {"detergent": "3"},
                        "l4": {"detergent": "5"}
                    }
                },
                "dehydration_time": {
                    "options": {
                        "8_mins": {"dehydration_time": 0},
                        "9_mins": {"dehydration_time": 1},
                        "10_mins": {"dehydration_time": 2},
                        "11_mins": {"dehydration_time": 3},
                        "12_mins": {"dehydration_time": 4}
                    }
                },
                "wash_time": {
                    "options": {
                        "l1": {"wash_time": 0},
                        "l2": {"wash_time": 1},
                        "l3": {"wash_time": 2},
                        "l4": {"wash_time": 3},
                        "l5": {"wash_time": 4}
                    }
                },
                "temperature": {
                    "options": {
                        "cold_water": {"temperature": "0"},
                        "20c": {"temperature": "20"},
                        "30c": {"temperature": "30"},
                        "40c": {"temperature": "40"},
                        "60c": {"temperature": "60"},
                        "95c": {"temperature": "95"}
                    }
                },
                "fresh_air_time": {
                    "options": {
                        "2_hours": {"fresh_air_time": 2},
                        "4_hours": {"fresh_air_time": 4},
                        "6_hours": {"fresh_air_time": 6},
                        "8_hours": {"fresh_air_time": 8}
                    },
                    "command": {"protocol_v": 2}
                }
            },
            Platform.BINARY_SENSOR: {
                "door_opened": {
                    "device_class": BinarySensorDeviceClass.OPENING
                },
                "detergent_lack": {
                    "device_class": BinarySensorDeviceClass.PROBLEM
                },
                "bucket_water_overheating": {
                    "device_class": BinarySensorDeviceClass.PROBLEM
                },
                "down_light": {
                    "device_class": BinarySensorDeviceClass.OPENING
                },
                "appointment": {
                    "rationale": ["off", "on"]
                }
            },
            Platform.SENSOR: {
                "running_status": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "appointment_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "remain_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "progress": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "error_code": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "wash_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "dehydration_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "water_consumption_once": {
                    "device_class": SensorDeviceClass.VOLUME,
                    "unit_of_measurement": UnitOfVolume.LITERS,
                    "state_class": SensorStateClass.TOTAL,
                    "suggested_display_precision": 1
                },
                "power_consumption_once": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": "kWh",
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 3
                }
            }
        }
    },
    "38138392": {
        "rationale": ["off", "on"],
        "calculate": {
            "get": [
                {
                    "lvalue": "[power_consumption_once]",
                    "rvalue": "float([power_consumption] / 1000.0)"
                },
                {
                    "lvalue": "[water_consumption_once]",
                    "rvalue": "float([water_consumption] / 10.0)"
                },
            ],
        },
        "entities": {
            Platform.LOCK: {
                "lock": {
                    "translation_key": "child_lock"
                }
            },
            Platform.SWITCH: {
                "power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"],
                },
                "nightly": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "steam_wash": {
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "ultraviolet_lamp": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["0", "1"]
                },
                "microbubble": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1]
                },
                "wind_dispel": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["0", "1"]
                },
                "cycle_memory": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "command": {"protocol_v": 2}
                }
            },
            Platform.SELECT: {
                "mode": {
                    "options": {
                        "normal": {"mode": "normal"},
                        "factory_test": {"mode": "factory_test"},
                        "service": {"mode": "service"},
                        "normal_continus": {"mode": "normal_continus"}
                    }
                },
                "program": {
                    "options": {
                        "wash_cotton": {"program": "cotton"},
                        "wash_eco": {"program": "eco"},
                        "wash_quick": {"program": "fast_wash"},
                        "wash_mixed": {"program": "mixed_wash"},
                        "wash_tub_clean": {"program": "ssp"},
                        "wash_sportswear": {"program": "sport_clothes"},
                        "wash_spin_only": {"program": "single_dehytration"},
                        "wash_rinse_spin": {"program": "rinsing_dehydration"},
                        "wash_down_jacket": {"program": "down_jacket"},
                        "wash_kids": {"program": "kids"},
                        "wash_essence_30": {"program": "fast_wash_30"},
                        "wash_soak": {"program": "steep"},
                        "wash_cold_wash": {"program": "cold_wash"},
                        "wash_mite_removal": {"program": "remove_mite_wash"},
                        "wash_towel": {"program": "bath_towel"},
                        "wash_wool": {"program": "green_wool"},
                        "wash_warm_care": {"program": "steam_sterilize_wash"},
                        "wash_stain_removal": {"program": "clean_stains"},
                        "wash_deep_tub_clean": {"program": 163},
                        "wash_big": {"program": 223},
                        "wash_lint_removal": {"program": 240},
                        "wash_dry_mixed": {"program": 70},
                        "wash_dry_stain_removal": {"program": 72},
                        "wash_dry_wool": {"program": 73},
                        "wash_dry_down_jacket": {"program": 75},
                        "wash_dry_cotton": {"program": 84},
                        "wash_dry_kids": {"program": 86},
                        "wash_dry_sportswear": {"program": 90},
                        "wash_dry_quick": {"program": 91},
                        "wash_dry_5kg": {"program": 92},
                        "wash_dry_towel": {"program": 95},
                        "wash_dry_big": {"program": 224},
                        "wash_dry_mite_removal": {"program": 234},
                        "wash_dry_lint_removal": {"program": 281},
                        "wash_dry_warm_care": {"program": 284},
                        "dry_mixed": {"program": 166},
                        "dry_3kg": {"program": 167},
                        "dry_wool": {"program": 168},
                        "dry_down_jacket": {"program": 169},
                        "dry_kids": {"program": 172},
                        "dry_mite_removal": {"program": 174},
                        "dry_timed": {"program": 175},
                        "dry_cotton": {"program": 181},
                        "dry_sportswear": {"program": 182},
                        "dry_small_items": {"program": 188},
                        "dry_towel": {"program": 216},
                        "dry_quick": {"program": 219},
                        "dry_big": {"program": 229},
                        "dry_lint_removal": {"program": 282},
                        "care_down_jacket": {"program": 178},
                        "care_bedding": {"program": 187},
                        "care_baby_clothes": {"program": 194},
                        "care_wool": {"program": 195},
                        "care_big": {"program": 267},
                        "care_cotton": {"program": 268},
                        "care_sportswear": {"program": 269},
                        "care_air_refresh": {"program": 271},
                        "care_mixed": {"program": 277},
                        "care_lint_removal": {"program": 283}
                    }
                },
                "dehydration_speed": {
                    "options": {
                        "no_spin": {"dehydration_speed": "0"},
                        "400rpm": {"dehydration_speed": "400"},
                        "600rpm": {"dehydration_speed": "600"},
                        "800rpm": {"dehydration_speed": "800"},
                        "1000rpm": {"dehydration_speed": "1000"},
                        "1200rpm": {"dehydration_speed": "1200"},
                        "1400rpm": {"dehydration_speed": "1400"}
                    }
                },
                "soak_count": {
                    "options": {
                        "1_time": {"soak_count": "1"},
                        "2_times": {"soak_count": "2"},
                        "3_times": {"soak_count": "3"},
                        "4_times": {"soak_count": "4"}
                    }
                },
                "water_level": {
                    "options": {
                        "auto": {"water_level": "auto"},
                        "l1": {"water_level": "low"},
                        "l2": {"water_level": "mid"},
                        "l3": {"water_level": "high"},
                        "l4": {"water_level": "4"}
                    }
                },
                "detergent": {
                    "options": {
                        "smart": {"detergent": "4"},
                        "off": {"detergent": "0"},
                        "l1": {"detergent": "1"},
                        "l2": {"detergent": "2"},
                        "l3": {"detergent": "3"},
                        "l4": {"detergent": "5"}
                    }
                },
                "softener": {
                    "options": {
                        "off": {"softener": "0"},
                        "auto": {"softener": "1"},
                        "l1": {"softener": "2"},
                        "l2": {"softener": "3"},
                        "l3": {"softener": "4"},
                        "l4": {"softener": "5"}
                    }
                },
                "dehydration_time": {
                    "options": {
                        "8_mins": {"dehydration_time": 0},
                        "9_mins": {"dehydration_time": 1},
                        "10_mins": {"dehydration_time": 2},
                        "11_mins": {"dehydration_time": 3},
                        "12_mins": {"dehydration_time": 4}
                    }
                },
                "wash_time": {
                    "options": {
                        "l1": {"wash_time": 0},
                        "l2": {"wash_time": 1},
                        "l3": {"wash_time": 2},
                        "l4": {"wash_time": 3},
                        "l5": {"wash_time": 4}
                    }
                },
                "temperature": {
                    "options": {
                        "cold_water": {"temperature": "0"},
                        "20c": {"temperature": "20"},
                        "30c": {"temperature": "30"},
                        "40c": {"temperature": "40"},
                        "60c": {"temperature": "60"},
                        "95c": {"temperature": "95"}
                    }
                },
                "stains": {
                    "options": {
                        "off": {"stains": "0"},
                        "sauce": {"stains": "83"},
                        "fruit": {"stains": "85"},
                        "makeup": {"stains": "84"}
                    }
                },
                "dryer": {
                    "options": {
                        "off": {"dryer": "0"},
                        "low_temp_dry": {"dryer": "3"},
                        "high_temp_dry": {"dryer": "1"},
                        "30_min": {"dryer": "4"},
                        "60_min": {"dryer": "5"},
                        "90_min": {"dryer": "6"},
                        "120_min": {"dryer": "7"},
                        "180_min": {"dryer": "11"}
                    }
                },
                "fresh_air_time": {
                    "options": {
                        "2_hours": {"fresh_air_time": 2},
                        "4_hours": {"fresh_air_time": 4},
                        "6_hours": {"fresh_air_time": 6},
                        "8_hours": {"fresh_air_time": 8}
                    },
                    "command": {"protocol_v": 2}
                }
            },
            Platform.BINARY_SENSOR: {
                "door_opened": {
                    "device_class": BinarySensorDeviceClass.OPENING,
                },
                "detergent_lack": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "softener_lack": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "bucket_water_overheating": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                },
                "down_light": {
                    "device_class": BinarySensorDeviceClass.OPENING
                }
            },
            Platform.SENSOR: {
                "running_status": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "remain_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "progress": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "error_code": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "wash_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "dehydration_time_value": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "water_consumption_once": {
                    "device_class": SensorDeviceClass.VOLUME,
                    "unit_of_measurement": UnitOfVolume.LITERS,
                    "state_class": SensorStateClass.TOTAL,
                    "suggested_display_precision": 1
                },
                "power_consumption_once": {
                    "device_class": SensorDeviceClass.ENERGY,
                    "unit_of_measurement": "kWh",
                    "state_class": SensorStateClass.TOTAL_INCREASING,
                    "suggested_display_precision": 3
                }
            }
        }
    }
}
