from custom_components.midea_smart_home.device_mapping._common import *

DEVICE_MAPPING = {
    "default": {
        "rationale": ["off", "on"],
        "initial_query": [
            {"db"},
            {"dc"}
        ],
        "entities": {
            Platform.LOCK: {
                "db_baby_lock": {
                    "rationale": [0, 1],
                    "command": {"db_location": 2},
                    "translation_key": "db_baby_lock_b"
                },
                "dc_baby_lock": {
                    "rationale": [0, 1],
                    "command": {"dc_location": 1},
                    "translation_key": "dc_baby_lock_t"
                }
            },
            Platform.SWITCH: {
                "db_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["off", "on"],
                    "command": {"db_location": 2},
                    "translation_key": "db_power_b"
                },
                "db_control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"],
                    "command": {"db_location": 2},
                    "translation_key": "db_control_status_b"
                },
                "db_voice_not_disturb_switch": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                    "command": {"db_location": 2},
                    "translation_key": "db_voice_not_disturb_switch_b"
                },
                "db_cycle_memory": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                    "command": {"db_location": 2},
                    "translation_key": "db_cycle_memory_b"
                },
                "dc_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["off", "on"],
                    "command": {"dc_location": 1},
                    "translation_key": "dc_power_t"
                },
                "dc_control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"],
                    "command": {"dc_location": 1},
                    "translation_key": "dc_control_status_t"
                },
                "dc_sterilize": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                    "command": {"dc_location": 1},
                    "translation_key": "dc_sterilize_t"
                },
                "dc_prevent_wrinkle": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                    "command": {"dc_location": 1},
                    "translation_key": "dc_prevent_wrinkle_t"
                }
            },
            Platform.SELECT: {
                "db_program": {
                    "options": {
                        "mixed_wash": {"db_program": "mixed_wash"},
                        "fast_wash": {"db_program": "fast_wash"},
                        "single_dehytration": {"db_program": "single_dehytration"},
                        "rinsing_dehydration": {"db_program": "rinsing_dehydration"},
                        "fast_wash_30": {"db_program": "fast_wash_30"},
                        "eco": {"db_program": "eco"},
                        "down_jacket": {"db_program": "down_jacket"},
                        "ssp": {"db_program": "ssp"},
                        "cotton": {"db_program": "cotton"},
                        "steep": {"db_program": "steep"},
                        "big": {"db_program": "big"},
                        "enzyme": {"db_program": "enzyme"},
                        "baby_clothes": {"db_program": "baby_clothes"},
                        "remove_mite_wash": {"db_program": "remove_mite_wash"},
                        "shirt": {"db_program": "shirt"},
                        "wool": {"db_program": "green_wool"},
                        "steam_sterilize_wash": {"db_program": "steam_sterilize_wash"},
                        "outdoor": {"db_program": "outdoor"},
                        "towel": {"db_program": "bath_towel"},
                        "jean": {"db_program": "jean"},
                        "fiber": {"db_program": "fiber"},
                        "sport_clothes": {"db_program": "sport_clothes"},
                        "color": {"db_program": "color"},
                        "intelligent": {"db_program": "intelligent"},
                        "quick_wash": {"db_program": "quick_wash"},
                        "underwear": {"db_program": "underwear"},
                        "air_wash": {"db_program": "air_wash"},
                        "kids": {"db_program": "kids"},
                        "water_baby_clothes": {"db_program": "water_baby_clothes"},
                        "water_shirt": {"db_program": "water_shirt"},
                        "water_mixed_wash": {"db_program": "water_mixed_wash"},
                        "water_fiber": {"db_program": "water_fiber"},
                        "water_kids": {"db_program": "water_kids"},
                        "water_underwear": {"db_program": "water_underwear"},
                        "specialist": {"db_program": "specialist"},
                        "love": {"db_program": "love"},
                        "water_intelligent": {"db_program": "water_intelligent"},
                        "water_steep": {"db_program": "water_steep"},
                        "water_fast_wash_30": {"db_program": "water_fast_wash_30"},
                        "new_water_cotton": {"db_program": "new_water_cotton"},
                        "water_eco": {"db_program": "water_eco"},
                        "self_wash_5": {"db_program": "self_wash_5"},
                        "fast_wash_min": {"db_program": "fast_wash_min"},
                        "mixed_wash_min": {"db_program": "mixed_wash_min"},
                        "dehydration_min": {"db_program": "dehydration_min"},
                        "self_wash_min": {"db_program": "self_wash_min"},
                        "baby_clothes_min": {"db_program": "baby_clothes_min"},
                        "silk_wash": {"db_program": "silk_wash"},
                        "prevent_allergy": {"db_program": "prevent_allergy"},
                        "cold_wash": {"db_program": "cold_wash"},
                        "soft_wash": {"db_program": "soft_wash"},
                        "water_intense_wash": {"db_program": "water_intense_wash"},
                        "water_outdoor": {"db_program": "water_outdoor"},
                        "spring_autumn_wash": {"db_program": "spring_autumn_wash"},
                        "summer_wash": {"db_program": "summer_wash"},
                        "winter_wash": {"db_program": "winter_wash"},
                        "new_clothes_wash": {"db_program": "new_clothes_wash"},
                        "silk": {"db_program": "silk"},
                        "insight_wash": {"db_program": "insight_wash"},
                        "fitness_clothes": {"db_program": "fitness_clothes"},
                        "mink": {"db_program": "mink"},
                        "fresh_air": {"db_program": "fresh_air"},
                        "jacket": {"db_program": "jacket"},
                        "night_fresh_wash": {"db_program": "night_fresh_wash"},
                        "heart_wash": {"db_program": "heart_wash"},
                        "water_cold_wash": {"db_program": "water_cold_wash"},
                        "water_prevent_allergy": {"db_program": "water_prevent_allergy"},
                        "water_remove_mite_wash": {"db_program": "water_remove_mite_wash"},
                        "water_ssp": {"db_program": "water_ssp"},
                        "standard": {"db_program": "standard"},
                        "cook_wash": {"db_program": "cook_wash"},
                        "fresh_remove_wrinkle": {"db_program": "fresh_remove_wrinkle"},
                        "sterilize_wash": {"db_program": "sterilize_wash"},
                    },
                },
                "db_temperature": {
                    "options": {
                        "cold_water": {"db_temperature": 1},
                        "30c": {"db_temperature": 3},
                        "40c": {"db_temperature": 4},
                        "60c": {"db_temperature": 5},
                        "95c": {"db_temperature": 6},
                    },
                    "command": {"db_location": 2},
                    "translation_key": "db_temperature_b"
                },
                "db_detergent": {
                    "options": {
                        "off": {"db_detergent": 0},
                        "l1": {"db_detergent": 1},
                        "l2": {"db_detergent": 2},
                        "l3": {"db_detergent": 3},
                        "l4": {"db_detergent": 4},
                    },
                    "command": {"db_location": 2},
                    "translation_key": "db_detergent_b"
                },
                "db_dehydration_speed": {
                    "options": {
                        "no_spin": {"db_dehydration_speed": 0},
                        "800rpm": {"db_dehydration_speed": 3},
                        "1000rpm": {"db_dehydration_speed": 4},
                    },
                    "command": {"db_location": 2},
                    "translation_key": "db_dehydration_speed_b"
                },
                "db_rinse_count": {
                    "options": {
                        "1_time": {"db_rinse_count": 1},
                        "2_times": {"db_rinse_count": 2},
                        "3_times": {"db_rinse_count": 3},
                        "4_times": {"db_rinse_count": 4},
                        "5_times": {"db_rinse_count": 5},
                    },
                    "command": {"db_location": 2},
                    "translation_key": "db_rinse_count_b"
                },
                "dc_program": {
                    "options": {
                        "mixed_dry": {"dc_program": "mixed_wash"},
                        "quick_dry": {"dc_program": "quick_dry"},
                        "big_dry": {"dc_program": "big"},
                        "sterilize_dry": {"dc_program": "degerm"},
                        "air_wash": {"dc_program": "air_wash"},
                        "fixed_time_dry": {"dc_program": "fixed_time_dry"},
                        "shirt": {"dc_program": "shirt"},
                        "wool_care": {"dc_program": "wool_care"},
                        "jean": {"dc_program": "jean"},
                        "baby_clothes": {"dc_program": "baby_clothes"},
                        "cotton": {"dc_program": "cotton"},
                        "outdoor": {"dc_program": "outdoor"},
                        "hot_wind_dry": {"dc_program": "hot_air_dry"},
                        "fresh_air": {"dc_program": "cold_air_fresh_air"},
                        "towel": {"dc_program": "towel"},
                        "down_jacket": {"dc_program": "down_jacket"},
                        "fiber": {"dc_program": "fiber"},
                        "bedsheet": {"dc_program": "bedsheet"},
                        "plush": {"dc_program": "plush"},
                        "wool": {"dc_program": "wool"},
                        "dehumidify": {"dc_program": "dehumidify"},
                        "sport_clothes": {"dc_program": "sport_clothes"},
                        "underwear": {"dc_program": "underwear"},
                        "standard": {"dc_program": "standard"},
                        "low_temp_dry": {"dc_program": "low_temp_dry"},
                        "eco_dry": {"dc_program": "eco_dry"},
                        "intelligent_dry": {"dc_program": "intelligent_dry"},
                        "steam_care": {"dc_program": "steam_care"},
                        "night_dry": {"dc_program": "night_dry"},
                        "bracket_dry": {"dc_program": "bracket_dry"},
                        "western_trouser": {"dc_program": "western_trouser"},
                        "dehumidification": {"dc_program": "dehumidification"},
                        "silk": {"dc_program": "silk"},
                    },
                },
                "dc_intensity": {
                    "options": {
                        "iron_now": {"dc_intensity": 1},
                        "wear_now": {"dc_intensity": 2},
                        "store": {"dc_intensity": 3},
                    },
                    "command": {"dc_location": 1},
                    "translation_key": "dc_intensity_t"
                }
            },
            Platform.BINARY_SENSOR: {
                "db_detergent_needed": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                    "translation_key": "db_detergent_needed_b"
                }
            },
            Platform.SENSOR: {
                "db_error_code": {
                    "device_class": SensorDeviceClass.ENUM,
                    "translation_key": "db_error_code_b"
                },
                "db_remain_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "db_remain_time_b"
                },
                "db_progress": {
                    "device_class": SensorDeviceClass.ENUM,
                    "translation_key": "db_progress_b"
                },
                "db_running_status": {
                    "device_class": SensorDeviceClass.ENUM,
                    "translation_key": "db_running_status_b"
                },
                "dc_error_code": {
                    "device_class": SensorDeviceClass.ENUM,
                    "translation_key": "dc_error_code_t"
                },
                "dc_remain_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "dc_remain_time_t"
                },
                "dc_dry_status": {
                    "device_class": SensorDeviceClass.ENUM,
                    "translation_key": "dc_dry_status_t"
                },
                "dc_running_status": {
                    "device_class": SensorDeviceClass.ENUM,
                    "translation_key": "dc_running_status_t"
                },
                "dc_dry_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "dc_dry_time_t"
                }
            }
        }
    },
    "default_compound_washer": {
        "rationale": ["off", "on"],
        "initial_query": [
            {"db"},
            {"dc"}
        ],
        "entities": {
            Platform.LOCK: {
                "db_baby_lock": {
                    "rationale": [0, 1],
                    "command": {"db_location": 2},
                    "translation_key": "db_baby_lock_b"
                },
                "dc_baby_lock": {
                    "rationale": [0, 1],
                    "command": {"dc_location": 1},
                    "translation_key": "dc_baby_lock_t"
                }
            },
            Platform.SWITCH: {
                "db_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["off", "on"],
                    "command": {"db_location": 2},
                    "translation_key": "db_power_b"
                },
                "db_control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"],
                    "command": {"db_location": 2},
                    "translation_key": "db_control_status_b"
                },
                "db_voice_not_disturb_switch": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                    "command": {"db_location": 2},
                    "translation_key": "db_voice_not_disturb_switch_b"
                },
                "db_cycle_memory": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                    "command": {"db_location": 2},
                    "translation_key": "db_cycle_memory_b"
                },
                "dc_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["off", "on"],
                    "command": {"dc_location": 1},
                    "translation_key": "dc_power_t"
                },
                "dc_control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"],
                    "command": {"dc_location": 1},
                    "translation_key": "dc_control_status_t"
                },
                "dc_sterilize": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                    "command": {"dc_location": 1},
                    "translation_key": "dc_sterilize_t"
                },
                "dc_prevent_wrinkle": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                    "command": {"dc_location": 1},
                    "translation_key": "dc_prevent_wrinkle_t"
                }
            },
            Platform.SELECT: {
                "db_program": {
                    "options": {
                        "mixed_wash": {"db_program": "mixed_wash"},
                        "fast_wash": {"db_program": "fast_wash"},
                        "single_dehytration": {"db_program": "single_dehytration"},
                        "rinsing_dehydration": {"db_program": "rinsing_dehydration"},
                        "fast_wash_30": {"db_program": "fast_wash_30"},
                        "eco": {"db_program": "eco"},
                        "down_jacket": {"db_program": "down_jacket"},
                        "ssp": {"db_program": "ssp"},
                        "cotton": {"db_program": "cotton"},
                        "steep": {"db_program": "steep"},
                        "big": {"db_program": "big"},
                        "enzyme": {"db_program": "enzyme"},
                        "baby_clothes": {"db_program": "baby_clothes"},
                        "remove_mite_wash": {"db_program": "remove_mite_wash"},
                        "shirt": {"db_program": "shirt"},
                        "wool": {"db_program": "green_wool"},
                        "steam_sterilize_wash": {"db_program": "steam_sterilize_wash"},
                        "outdoor": {"db_program": "outdoor"},
                        "towel": {"db_program": "bath_towel"},
                        "jean": {"db_program": "jean"},
                        "fiber": {"db_program": "fiber"},
                        "sport_clothes": {"db_program": "sport_clothes"},
                        "color": {"db_program": "color"},
                        "intelligent": {"db_program": "intelligent"},
                        "quick_wash": {"db_program": "quick_wash"},
                        "underwear": {"db_program": "underwear"},
                        "air_wash": {"db_program": "air_wash"},
                        "kids": {"db_program": "kids"},
                        "water_baby_clothes": {"db_program": "water_baby_clothes"},
                        "water_shirt": {"db_program": "water_shirt"},
                        "water_mixed_wash": {"db_program": "water_mixed_wash"},
                        "water_fiber": {"db_program": "water_fiber"},
                        "water_kids": {"db_program": "water_kids"},
                        "water_underwear": {"db_program": "water_underwear"},
                        "specialist": {"db_program": "specialist"},
                        "love": {"db_program": "love"},
                        "water_intelligent": {"db_program": "water_intelligent"},
                        "water_steep": {"db_program": "water_steep"},
                        "water_fast_wash_30": {"db_program": "water_fast_wash_30"},
                        "new_water_cotton": {"db_program": "new_water_cotton"},
                        "water_eco": {"db_program": "water_eco"},
                        "self_wash_5": {"db_program": "self_wash_5"},
                        "fast_wash_min": {"db_program": "fast_wash_min"},
                        "mixed_wash_min": {"db_program": "mixed_wash_min"},
                        "dehydration_min": {"db_program": "dehydration_min"},
                        "self_wash_min": {"db_program": "self_wash_min"},
                        "baby_clothes_min": {"db_program": "baby_clothes_min"},
                        "silk_wash": {"db_program": "silk_wash"},
                        "prevent_allergy": {"db_program": "prevent_allergy"},
                        "cold_wash": {"db_program": "cold_wash"},
                        "soft_wash": {"db_program": "soft_wash"},
                        "water_intense_wash": {"db_program": "water_intense_wash"},
                        "water_outdoor": {"db_program": "water_outdoor"},
                        "spring_autumn_wash": {"db_program": "spring_autumn_wash"},
                        "summer_wash": {"db_program": "summer_wash"},
                        "winter_wash": {"db_program": "winter_wash"},
                        "new_clothes_wash": {"db_program": "new_clothes_wash"},
                        "silk": {"db_program": "silk"},
                        "insight_wash": {"db_program": "insight_wash"},
                        "fitness_clothes": {"db_program": "fitness_clothes"},
                        "mink": {"db_program": "mink"},
                        "fresh_air": {"db_program": "fresh_air"},
                        "jacket": {"db_program": "jacket"},
                        "night_fresh_wash": {"db_program": "night_fresh_wash"},
                        "heart_wash": {"db_program": "heart_wash"},
                        "water_cold_wash": {"db_program": "water_cold_wash"},
                        "water_prevent_allergy": {"db_program": "water_prevent_allergy"},
                        "water_remove_mite_wash": {"db_program": "water_remove_mite_wash"},
                        "water_ssp": {"db_program": "water_ssp"},
                        "standard": {"db_program": "standard"},
                        "cook_wash": {"db_program": "cook_wash"},
                        "fresh_remove_wrinkle": {"db_program": "fresh_remove_wrinkle"},
                        "sterilize_wash": {"db_program": "sterilize_wash"},
                    },
                },
                "db_temperature": {
                    "options": {
                        "cold_water": {"db_temperature": 1},
                        "30c": {"db_temperature": 3},
                        "40c": {"db_temperature": 4},
                        "60c": {"db_temperature": 5},
                        "95c": {"db_temperature": 6},
                    },
                    "command": {"db_location": 2},
                    "translation_key": "db_temperature_b"
                },
                "db_detergent": {
                    "options": {
                        "off": {"db_detergent": 0},
                        "l1": {"db_detergent": 1},
                        "l2": {"db_detergent": 2},
                        "l3": {"db_detergent": 3},
                        "l4": {"db_detergent": 4},
                    },
                    "command": {"db_location": 2},
                    "translation_key": "db_detergent_b"
                },
                "db_dehydration_speed": {
                    "options": {
                        "no_spin": {"db_dehydration_speed": 0},
                        "800rpm": {"db_dehydration_speed": 3},
                        "1000rpm": {"db_dehydration_speed": 4},
                    },
                    "command": {"db_location": 2},
                    "translation_key": "db_dehydration_speed_b"
                },
                "db_rinse_count": {
                    "options": {
                        "1_time": {"db_rinse_count": 1},
                        "2_times": {"db_rinse_count": 2},
                        "3_times": {"db_rinse_count": 3},
                        "4_times": {"db_rinse_count": 4},
                        "5_times": {"db_rinse_count": 5},
                    },
                    "command": {"db_location": 2},
                    "translation_key": "db_rinse_count_b"
                },
                "dc_program": {
                    "options": {
                        "mixed_dry": {"dc_program": "mixed_wash"},
                        "quick_dry": {"dc_program": "quick_dry"},
                        "big_dry": {"dc_program": "big"},
                        "sterilize_dry": {"dc_program": "degerm"},
                        "air_wash": {"dc_program": "air_wash"},
                        "fixed_time_dry": {"dc_program": "fixed_time_dry"},
                        "shirt": {"dc_program": "shirt"},
                        "wool_care": {"dc_program": "wool_care"},
                        "jean": {"dc_program": "jean"},
                        "baby_clothes": {"dc_program": "baby_clothes"},
                        "cotton": {"dc_program": "cotton"},
                        "outdoor": {"dc_program": "outdoor"},
                        "hot_wind_dry": {"dc_program": "hot_air_dry"},
                        "fresh_air": {"dc_program": "cold_air_fresh_air"},
                        "towel": {"dc_program": "towel"},
                        "down_jacket": {"dc_program": "down_jacket"},
                        "fiber": {"dc_program": "fiber"},
                        "bedsheet": {"dc_program": "bedsheet"},
                        "plush": {"dc_program": "plush"},
                        "wool": {"dc_program": "wool"},
                        "dehumidify": {"dc_program": "dehumidify"},
                        "sport_clothes": {"dc_program": "sport_clothes"},
                        "underwear": {"dc_program": "underwear"},
                        "standard": {"dc_program": "standard"},
                        "low_temp_dry": {"dc_program": "low_temp_dry"},
                        "eco_dry": {"dc_program": "eco_dry"},
                        "intelligent_dry": {"dc_program": "intelligent_dry"},
                        "steam_care": {"dc_program": "steam_care"},
                        "night_dry": {"dc_program": "night_dry"},
                        "bracket_dry": {"dc_program": "bracket_dry"},
                        "western_trouser": {"dc_program": "western_trouser"},
                        "dehumidification": {"dc_program": "dehumidification"},
                        "silk": {"dc_program": "silk"},
                    },
                },
                "dc_intensity": {
                    "options": {
                        "iron_now": {"dc_intensity": 1},
                        "wear_now": {"dc_intensity": 2},
                        "store": {"dc_intensity": 3},
                    },
                    "command": {"dc_location": 1},
                    "translation_key": "dc_intensity_t"
                }
            },
            Platform.BINARY_SENSOR: {
                "db_detergent_needed": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                    "translation_key": "db_detergent_needed_b"
                }
            },
            Platform.SENSOR: {
                "db_error_code": {
                    "device_class": SensorDeviceClass.ENUM,
                    "translation_key": "db_error_code_b"
                },
                "db_remain_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "db_remain_time_b"
                },
                "db_progress": {
                    "device_class": SensorDeviceClass.ENUM,
                    "translation_key": "db_progress_b"
                },
                "db_running_status": {
                    "device_class": SensorDeviceClass.ENUM,
                    "translation_key": "db_running_status_b"
                },
                "dc_error_code": {
                    "device_class": SensorDeviceClass.ENUM,
                    "translation_key": "dc_error_code_t"
                },
                "dc_remain_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "dc_remain_time_t"
                },
                "dc_dry_status": {
                    "device_class": SensorDeviceClass.ENUM,
                    "translation_key": "dc_dry_status_t"
                },
                "dc_running_status": {
                    "device_class": SensorDeviceClass.ENUM,
                    "translation_key": "dc_running_status_t"
                },
                "dc_dry_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "dc_dry_time_t"
                }
            }
        }
    },
    "38208002": {
        "rationale": ["off", "on"],
        "initial_query": [
            {"db"},
            {"dc"}
        ],
        "entities": {
            Platform.LOCK: {
                "db_baby_lock": {
                    "rationale": [0, 1],
                    "command": {"db_location": 2},
                    "translation_key": "db_baby_lock_b"
                },
                "dc_baby_lock": {
                    "rationale": [0, 1],
                    "command": {"dc_location": 1},
                    "translation_key": "dc_baby_lock_t"
                }
            },
            Platform.SWITCH: {
                "db_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["off", "on"],
                    "command": {"db_location": 2},
                    "translation_key": "db_power_b"
                },
                "db_control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"],
                    "command": {"db_location": 2},
                    "translation_key": "db_control_status_b"
                },
                "db_voice_not_disturb_switch": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                    "command": {"db_location": 2},
                    "translation_key": "db_voice_not_disturb_switch_b"
                },
                "db_cycle_memory": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                    "command": {"db_location": 2},
                    "translation_key": "db_cycle_memory_b"
                },
                "dc_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["off", "on"],
                    "command": {"dc_location": 1},
                    "translation_key": "dc_power_t"
                },
                "dc_control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"],
                    "command": {"dc_location": 1},
                    "translation_key": "dc_control_status_t"
                },
                "dc_sterilize": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                    "command": {"dc_location": 1},
                    "translation_key": "dc_sterilize_t"
                },
                "dc_prevent_wrinkle": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                    "command": {"dc_location": 1},
                    "translation_key": "dc_prevent_wrinkle_t"
                }
            },
            Platform.SELECT: {
                "db_program": {
                    "options": {
                        "mixed_wash": {"db_program": "mixed_wash"},
                        "fast_wash": {"db_program": "fast_wash"},
                        "single_dehytration": {"db_program": "single_dehytration"},
                        "rinsing_dehydration": {"db_program": "rinsing_dehydration"},
                        "fast_wash_30": {"db_program": "fast_wash_30"},
                        "eco": {"db_program": "eco"},
                        "down_jacket": {"db_program": "down_jacket"},
                        "ssp": {"db_program": "ssp"},
                        "cotton": {"db_program": "cotton"},
                        "steep": {"db_program": "steep"},
                        "big": {"db_program": "big"},
                        "enzyme": {"db_program": "enzyme"},
                        "baby_clothes": {"db_program": "baby_clothes"},
                        "remove_mite_wash": {"db_program": "remove_mite_wash"},
                        "shirt": {"db_program": "shirt"},
                        "wool": {"db_program": "green_wool"},
                        "steam_sterilize_wash": {"db_program": "steam_sterilize_wash"},
                        "outdoor": {"db_program": "outdoor"},
                        "towel": {"db_program": "bath_towel"},
                        "jean": {"db_program": "jean"},
                    },
                    "command": {"db_location": 2},
                    "translation_key": "db_program_b"
                },
                "db_temperature": {
                    "options": {
                        "cold_water": {"db_temperature": 1},
                        "30c": {"db_temperature": 3},
                        "40c": {"db_temperature": 4},
                        "60c": {"db_temperature": 5},
                        "95c": {"db_temperature": 6},
                    },
                    "command": {"db_location": 2},
                    "translation_key": "db_temperature_b"
                },
                "db_detergent": {
                    "options": {
                        "off": {"db_detergent": 0},
                        "l1": {"db_detergent": 1},
                        "l2": {"db_detergent": 2},
                        "l3": {"db_detergent": 3},
                        "l4": {"db_detergent": 4},
                    },
                    "command": {"db_location": 2},
                    "translation_key": "db_detergent_b"
                },
                "db_dehydration_speed": {
                    "options": {
                        "no_spin": {"db_dehydration_speed": 0},
                        "800rpm": {"db_dehydration_speed": 3},
                        "1000rpm": {"db_dehydration_speed": 4},
                    },
                    "command": {"db_location": 2},
                    "translation_key": "db_dehydration_speed_b"
                },
                "db_rinse_count": {
                    "options": {
                        "1_time": {"db_rinse_count": 1},
                        "2_times": {"db_rinse_count": 2},
                        "3_times": {"db_rinse_count": 3},
                        "4_times": {"db_rinse_count": 4},
                        "5_times": {"db_rinse_count": 5},
                    },
                    "command": {"db_location": 2},
                    "translation_key": "db_rinse_count_b"
                },
                "dc_program": {
                    "options": {
                        "mixed_dry": {"dc_program": "mixed_wash"},
                        "quick_dry": {"dc_program": "quick_dry"},
                        "big_dry": {"dc_program": "big"},
                        "sterilize_dry": {"dc_program": "degerm"},
                        "air_wash": {"dc_program": "air_wash"},
                        "fixed_time_dry": {"dc_program": "fixed_time_dry"},
                        "shirt": {"dc_program": "shirt"},
                        "wool_care": {"dc_program": "wool_care"},
                        "jean": {"dc_program": "jean"},
                        "baby_clothes": {"dc_program": "baby_clothes"},
                        "cotton": {"dc_program": "cotton"},
                        "outdoor": {"dc_program": "outdoor"},
                        "hot_wind_dry": {"dc_program": "hot_air_dry"},
                        "fresh_air": {"dc_program": "cold_air_fresh_air"},
                        "towel": {"dc_program": "towel"},
                        "down_jacket": {"dc_program": "down_jacket"},
                    },
                    "command": {"dc_location": 1},
                    "translation_key": "dc_program_t"
                },
                "dc_intensity": {
                    "options": {
                        "iron_now": {"dc_intensity": 1},
                        "wear_now": {"dc_intensity": 2},
                        "store": {"dc_intensity": 3},
                    },
                    "command": {"dc_location": 1},
                    "translation_key": "dc_intensity_t"
                }
            },
            Platform.BINARY_SENSOR: {
                "db_detergent_needed": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                    "translation_key": "db_detergent_needed_b"
                }
            },
            Platform.SENSOR: {
                "db_error_code": {
                    "device_class": SensorDeviceClass.ENUM,
                    "translation_key": "db_error_code_b"
                },
                "db_remain_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "db_remain_time_b"
                },
                "db_progress": {
                    "device_class": SensorDeviceClass.ENUM,
                    "translation_key": "db_progress_b"
                },
                "db_running_status": {
                    "device_class": SensorDeviceClass.ENUM,
                    "translation_key": "db_running_status_b"
                },
                "dc_error_code": {
                    "device_class": SensorDeviceClass.ENUM,
                    "translation_key": "dc_error_code_t"
                },
                "dc_remain_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "dc_remain_time_t"
                },
                "dc_dry_status": {
                    "device_class": SensorDeviceClass.ENUM,
                    "translation_key": "dc_dry_status_t"
                },
                "dc_running_status": {
                    "device_class": SensorDeviceClass.ENUM,
                    "translation_key": "dc_running_status_t"
                },
                "dc_dry_time": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT,
                    "translation_key": "dc_dry_time_t"
                }
            }
        }
    },
    ("tndd20_08aide", "tndd20_08aidew", "384L1161", "384L1181", "385P0519"): {
        "rationale": ["off", "on"],
        # Physical drum ids used by polling D9 devices. Most models report
        # left=1 / right=2, but some use left=3 / right=4 instead. The poll
        # thread and 03db parsing read this mapping; entity db_location
        # options must be written with the same raw ids (1/2 here, 3/4 on
        # such models).
        "drum_locations": {"left": 1, "right": 2},
        "initial_query": [
            {"db"}
        ],
        "entities": {
            Platform.LOCK: {
                "db_baby_lock": {
                    "rationale": [0, 1],
                    "translation_key": "child_lock"
                }
            },
            Platform.SWITCH: {
                "db_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "power"
                },
                "db_control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"],
                    "translation_key": "control_status"
                },
                "db_voice_not_disturb_switch": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                    "translation_key": "nightly"
                },
                "db_cycle_memory": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                    "translation_key": "cycle_memory"
                }
            },
            Platform.SELECT: {
                "db_location": {
                    "options": {
                        "left": {"db_location": 1},
                        "right": {"db_location": 2}
                    }
                },
                "db_program": {
                    "options": {
                        "baby_clothes": {"db_program": "baby_clothes"},
                        "baby_clothes_dry": {"db_program": 151},
                        "clean_stains": {"db_program": "clean_stains"},
                        "cold_wash": {"db_program": "cold_wash"},
                        "cook_wash": {"db_program": "cook_wash"},
                        "fast_wash": {"db_program": 137},
                        "hot_wind_dry": {"db_program": 153},
                        "rinsing_dehydration": {"db_program": "rinsing_dehydration"},
                        "self_wash_5": {"db_program": "self_wash_5"},
                        "single_dehytration": {"db_program": "single_dehytration"},
                        "single_drying": {"db_program": "single_drying"},
                        "small_wash_dry": {"db_program": 138},
                        "socks": {"db_program": 148},
                        "standard": {"db_program": "standard"},
                        "underpants": {"db_program": 156},
                        "underwear": {"db_program": "underwear"},
                        "water_ssp": {"db_program": "water_ssp"}
                   }
                },
                "db_temperature": {
                    "options": {
                        "cold_water": {"db_temperature": 1},
                        "30c": {"db_temperature": 3},
                        "40c": {"db_temperature": 4},
                        "60c": {"db_temperature": 5},
                        "95c": {"db_temperature": 6}
                    },
                    "translation_key": "temperature"
                },
                "db_detergent": {
                    "options": {
                        "off": {"db_detergent": 0},
                        "l1": {"db_detergent": 1},
                        "l2": {"db_detergent": 2},
                        "l3": {"db_detergent": 3}
                    },
                    "translation_key": "detergent"
                },
                "db_dehydration_speed": {
                    "options": {
                        "no_spin": {"db_dehydration_speed": 0},
                        "800rpm": {"db_dehydration_speed": 3},
                        "1000rpm": {"db_dehydration_speed": 4}
                    },
                    "translation_key": "dehydration_speed"
                },
                "db_rinse_count": {
                    "options": {
                        "1_time": {"db_rinse_count": 1},
                        "2_times": {"db_rinse_count": 2},
                        "3_times": {"db_rinse_count": 3},
                        "4_times": {"db_rinse_count": 4},
                        "5_times": {"db_rinse_count": 5}
                    },
                    "translation_key": "soak_count"
                },
                "db_dry": {
                    "options": {
                        "off": {"db_dry": 0},
                        "smart": {"db_dry": 1},
                        "timer_240": {"db_dry": 12},
                        "timer_180": {"db_dry": 11},
                        "timer_120": {"db_dry": 7},
                        "timer_60": {"db_dry": 5},
                        "timer_30": {"db_dry": 4}
                    }
                }
            },
            Platform.BINARY_SENSOR: {
                "db_detergent_needed_l": {
                    "device_class": BinarySensorDeviceClass.PROBLEM
                },
                "db_detergent_needed_r": {
                    "device_class": BinarySensorDeviceClass.PROBLEM
                }
            },
            Platform.SENSOR: {
                "db_error_code_l": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "db_remain_time_l": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "db_progress_l": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "db_running_status_l": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "db_error_code_r": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "db_remain_time_r": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "db_progress_r": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "db_running_status_r": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "db_remain_time_long": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    "38138899": {
        "rationale": ["off", "on"],
        "drum_locations": {"left": 3, "right": 4},
        "initial_query": [
            {"db"}
        ],
        "entities": {
            Platform.LOCK: {
                "db_baby_lock": {
                    "rationale": [0, 1],
                    "translation_key": "child_lock"
                }
            },
            Platform.SWITCH: {
                "db_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "power"
                },
                "db_control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"],
                    "translation_key": "control_status"
                },
                "db_cycle_memory": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                    "translation_key": "cycle_memory"
                },
                "db_nightly_wash": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1]
                }
            },
            Platform.SELECT: {
                "db_location": {
                    "options": {
                        "left": {"db_location": 3},
                        "right": {"db_location": 4}
                    }
                },
                "db_program": {
                    "options": {
                        "cook_wash": {"db_program": "cook_wash"},
                        "fast_wash": {"db_program": "fast_wash_min"},
                        "fast_wash_30": {"db_program": "fast_wash_30"},
                        "fast_wash_drying": {"db_program": 165},
                        "detergent_box_clean": {"db_program": 160},
                        "custom_detergent_box_clean": {"db_program": 159},
                        "rinsing_dehydration": {"db_program": "rinsing_dehydration"},
                        "self_wash_5": {"db_program": "self_wash_5"},
                        "single_dehytration": {"db_program": "single_dehytration"},
                        "single_drying": {"db_program": "single_drying"},
                        "socks": {"db_program": 148},
                        "standard": {"db_program": "standard"},
                        "degerm": {"db_program": "degerm"},
                        "underpants": {"db_program": 156},
                        "underwear": {"db_program": 144},
                        "blood_stain_wash": {"db_program": 143},
                        "yoga_clothes": {"db_program": "yoga_clothes"},
                        "light_down_jacket": {"db_program": "down_jacket"},
                        "baby_clothes": {"db_program": "baby_clothes_min"},
                        "oil_stains": {"db_program": 142},
                        "cotton": {"db_program": "cotton"},
                        "shirt": {"db_program": "shirt"},
                        "strong_wash": {"db_program": 149},
                        "mixed_dry": {"db_program": 166},
                        "baby_clothes_dry": {"db_program": 167},
                        "underpants_dry": {"db_program": 168},
                        "underwear_dry": {"db_program": 169},
                        "socks_dry": {"db_program": 170},
                        "silk_low_temp_dry": {"db_program": 171},
                    }
                },
                "db_temperature": {
                    "options": {
                        "cold_water": {"db_temperature": 1},
                        "30c": {"db_temperature": 3},
                        "40c": {"db_temperature": 4},
                        "60c": {"db_temperature": 5},
                        "95c": {"db_temperature": 6}
                    },
                    "translation_key": "temperature"
                },
                "db_detergent": {
                    "options": {
                        "off": {"db_detergent": 0},
                        "auto": {"db_detergent": 4},
                        "l1": {"db_detergent": 1},
                        "l2": {"db_detergent": 2},
                        "l3": {"db_detergent": 3},
                    },
                    "translation_key": "detergent"
                },
                "db_softener": {
                    "options": {
                        "off": {"db_softener": "0"},
                        "auto": {"db_softener": "1"},
                        "l1": {"db_softener": "2"},
                        "l2": {"db_softener": "3"},
                        "l3": {"db_softener": "4"}
                    },
                    "translation_key": "softener"
                },
                "db_dehydration_speed": {
                    "options": {
                        "no_spin": {"db_dehydration_speed": 0},
                        "800rpm": {"db_dehydration_speed": 3},
                        "1000rpm": {"db_dehydration_speed": 4},
                        "1200rpm": {"db_dehydration_speed": 5}
                    },
                    "translation_key": "dehydration_speed"
                },
                "db_rinse_count": {
                    "options": {
                        "1_time": {"db_rinse_count": 1},
                        "2_times": {"db_rinse_count": 2},
                        "3_times": {"db_rinse_count": 3},
                        "4_times": {"db_rinse_count": 4},
                        "5_times": {"db_rinse_count": 5}
                    },
                    "translation_key": "soak_count"
                },
                "db_dry": {
                    "options": {
                        "off": {"db_dry": 0},
                        "little": {"db_dry": 1},
                        "standard": {"db_dry": 2},
                        "timer_240": {"db_dry": 12},
                        "timer_180": {"db_dry": 11},
                        "timer_150": {"db_dry": 13},
                        "timer_120": {"db_dry": 7},
                        "timer_90": {"db_dry": 6},
                        "timer_60": {"db_dry": 5},
                        "timer_30": {"db_dry": 4}
                    }
                },
                "db_fresh_air_time": {
                    "options": {
                        "off": {"db_fresh_air_time": 0},
                        "2_hours": {"db_fresh_air_time": 2},
                        "4_hours": {"db_fresh_air_time": 4},
                        "6_hours": {"db_fresh_air_time": 6},
                        "8_hours": {"db_fresh_air_time": 8}
                    }
                },
            },
            Platform.BINARY_SENSOR: {
                "db_detergent_needed_l": {
                    "device_class": BinarySensorDeviceClass.PROBLEM
                },
                "db_detergent_needed_r": {
                    "device_class": BinarySensorDeviceClass.PROBLEM
                }
            },
            Platform.SENSOR: {
                "db_error_code_l": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "db_remain_time_l": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "db_progress_l": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "db_running_status_l": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "db_error_code_r": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "db_remain_time_r": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "db_progress_r": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "db_running_status_r": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "db_remain_time_long": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    },
    "38135636": {
        "rationale": ["off", "on"],
        "drum_locations": {"bottom": 2, "left": 3, "right": 4},
        "initial_query": [
            {"db"}
        ],
        "entities": {
            Platform.LOCK: {
                "db_baby_lock": {
                    "rationale": [0, 1],
                    "translation_key": "child_lock"
                }
            },
            Platform.SWITCH: {
                "db_power": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "translation_key": "power"
                },
                "db_control_status": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": ["pause", "start"],
                    "translation_key": "control_status"
                },
                "db_cycle_memory": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                    "translation_key": "cycle_memory"
                },
                "db_nightly_wash": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1]
                },
                "db_steam_wash": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                    "translation_key": "steam_wash"
                },
                "db_fast_clean_wash": {
                    "device_class": SwitchDeviceClass.SWITCH,
                    "rationale": [0, 1],
                    "translation_key": "db_fast_clean_wash_b"
                }
            },
            Platform.SELECT: {
                "db_location": {
                    "options": {
                        "left": {"db_location": 3},
                        "right": {"db_location": 4},
                        "bottom": {"db_location": 2}
                    }
                },
                "db_temperature": {
                    "options": {
                        "cold_water": {"db_temperature": 1},
                        "30c": {"db_temperature": 3},
                        "40c": {"db_temperature": 4},
                        "60c": {"db_temperature": 5},
                        "95c": {"db_temperature": 6}
                    },
                    "translation_key": "temperature"
                },
                "db_detergent": {
                    "options": {
                        "off": {"db_detergent": 0},
                        "auto": {"db_detergent": 4},
                        "l1": {"db_detergent": 1},
                        "l2": {"db_detergent": 2},
                        "l3": {"db_detergent": 3},
                    },
                    "translation_key": "detergent"
                },
                "db_softener": {
                    "options": {
                        "off": {"db_softener": "0"},
                        "auto": {"db_softener": "1"},
                        "l1": {"db_softener": "2"},
                        "l2": {"db_softener": "3"},
                        "l3": {"db_softener": "4"}
                    },
                    "translation_key": "softener"
                },
                "db_water_level": {
                    "options": {
                        "auto": {"db_water_level": 5},
                        "l1": {"db_water_level": 1},
                        "l2": {"db_water_level": 2},
                        "l3": {"db_water_level": 3},
                        "l4": {"db_water_level": 4}
                    },
                    "translation_key": "water_level"
                },
                "db_dehydration_speed": {
                    "options": {
                        "no_spin": {"db_dehydration_speed": 0},
                        "400rpm": {"db_dehydration_speed": 1},
                        "600rpm": {"db_dehydration_speed": 2},
                        "800rpm": {"db_dehydration_speed": 3},
                        "1000rpm": {"db_dehydration_speed": 4}
                    },
                    "translation_key": "dehydration_speed"
                },
                "db_dry": {
                    "options": {
                        "off": {"db_dry": "0"},
                        "low_temp_dry": {"db_dry": "3"},
                        "high_temp_dry": {"db_dry": "1"},
                        "30_min": {"db_dry": "4"},
                        "60_min": {"db_dry": "5"},
                        "90_min": {"db_dry": "6"},
                        "120_min": {"db_dry": "7"},
                        "180_min": {"db_dry": "11"}
                    },
                    "translation_key": "dryer"
                },
                "db_rinse_count": {
                    "options": {
                        "1_time": {"db_rinse_count": 1},
                        "2_times": {"db_rinse_count": 2},
                        "3_times": {"db_rinse_count": 3},
                        "4_times": {"db_rinse_count": 4},
                        "5_times": {"db_rinse_count": 5}
                    },
                    "translation_key": "soak_count"
                },
                "db_fresh_air_time": {
                    "options": {
                        "off": {"db_fresh_air_time": 0},
                        "2_hours": {"db_fresh_air_time": 2},
                        "4_hours": {"db_fresh_air_time": 4},
                        "6_hours": {"db_fresh_air_time": 6},
                        "8_hours": {"db_fresh_air_time": 8}
                    }
                },
                "db_program_b": {
                    "status_key": "db_program_b",
                    "command": {"db_location": 2},
                    "translation_key": "db_program_b",
                    "options": {
                        "air_wash": {"db_program": "air_wash"},
                        "big": {"db_program": "big"},
                        "cold_wash": {"db_program": "cold_wash"},
                        "cook_wash": {"db_program": "cook_wash"},
                        "cotton": {"db_program": "cotton"},
                        "deep_tub_self_clean": {"db_program": 66},
                        "detergent_box_clean": {"db_program": 160},
                        "down_jacket": {"db_program": "down_jacket"},
                        "essence_wash": {"db_program": 157},
                        "fast_wash": {"db_program": "fast_wash"},
                        "fast_wash_30": {"db_program": "fast_wash_30"},
                        "green_wool": {"db_program": "green_wool"},
                        "intelligent": {"db_program": "intelligent"},
                        "jacket": {"db_program": "jacket"},
                        "kids": {"db_program": "kids"},
                        "mixed_wash": {"db_program": "mixed_wash"},
                        "remove_mite_wash": {"db_program": "remove_mite_wash"},
                        "rinsing_dehydration": {"db_program": "rinsing_dehydration"},
                        "shirt": {"db_program": "shirt"},
                        "single_dehytration": {"db_program": "single_dehytration"},
                        "single_drying": {"db_program": "single_drying"},
                        "smart_wash_dry": {"db_program": 138},
                        "softener_box_clean": {"db_program": 161},
                        "ssp": {"db_program": "ssp"},
                        "steam_sterilize_wash": {"db_program": "steam_sterilize_wash"},
                        "steep": {"db_program": "steep"}
                    }
                },
                "db_program_l": {
                    "status_key": "db_program_l",
                    "command": {"db_location": 3},
                    "translation_key": "db_program_l",
                    "options": {
                        "air_wash": {"db_program": "air_wash"},
                        "cook_wash": {"db_program": "cook_wash"},
                        "fast_wash": {"db_program": "fast_wash"},
                        "fast_wash_30": {"db_program": "fast_wash_30"},
                        "mixed_wash": {"db_program": "mixed_wash"},
                        "remove_mite_wash": {"db_program": "remove_mite_wash"},
                        "rinsing_dehydration": {"db_program": "rinsing_dehydration"},
                        "single_dehytration": {"db_program": "single_dehytration"},
                        "single_drying": {"db_program": "single_drying"},
                        "smart_wash_dry": {"db_program": 138},
                        "socks": {"db_program": 148},
                        "ssp": {"db_program": "ssp"}
                    }
                },
                "db_program_r": {
                    "status_key": "db_program_r",
                    "command": {"db_location": 4},
                    "translation_key": "db_program_r",
                    "options": {
                        "air_wash": {"db_program": "air_wash"},
                        "blood_stain_wash": {"db_program": 143},
                        "bra": {"db_program": 144},
                        "cook_wash": {"db_program": "cook_wash"},
                        "detergent_box_clean": {"db_program": 159},
                        "fast_wash": {"db_program": "fast_wash"},
                        "fast_wash_30": {"db_program": "fast_wash_30"},
                        "mixed_wash": {"db_program": "mixed_wash"},
                        "remove_mite_wash": {"db_program": "remove_mite_wash"},
                        "rinsing_dehydration": {"db_program": "rinsing_dehydration"},
                        "single_dehytration": {"db_program": "single_dehytration"},
                        "single_drying": {"db_program": "single_drying"},
                        "smart_wash_dry": {"db_program": 138},
                        "ssp": {"db_program": "ssp"},
                        "underwear": {"db_program": 156}
                    }
                }
            },
            Platform.BINARY_SENSOR: {
                "db_detergent_needed_l": {
                    "device_class": BinarySensorDeviceClass.PROBLEM
                },
                "db_detergent_needed_r": {
                    "device_class": BinarySensorDeviceClass.PROBLEM
                },
                "db_detergent_needed_b": {
                    "device_class": BinarySensorDeviceClass.PROBLEM
                },
                "db_softener_needed": {
                    "device_class": BinarySensorDeviceClass.PROBLEM,
                    "translation_key": "db_softener_needed_b"
                }
            },
            Platform.SENSOR: {
                "db_error_code_l": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "db_remain_time_l": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "db_progress_l": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "db_running_status_l": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "db_error_code_r": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "db_remain_time_r": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "db_progress_r": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "db_running_status_r": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "db_error_code_b": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "db_remain_time_b": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "db_progress_b": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "db_running_status_b": {
                    "device_class": SensorDeviceClass.ENUM
                },
                "db_remain_time_long": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.MINUTES,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    }
}
