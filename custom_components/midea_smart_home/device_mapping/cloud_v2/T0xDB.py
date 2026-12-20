from custom_components.midea_smart_home.device_mapping._common import *

# Cloud V2 (Thing Model) mapping for Midea 0xDB front-load washers.
# Verified against MDH12F10 (product_model 38138392 / subtype 13924).
# Program table (59 entries) generated from the official device spec
#   https://wmspecs.oss-cn-hangzhou.aliyuncs.com/midea_json_new/DB/0000.db.13924.json

DEVICE_MAPPING = {
    "default": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.SELECT: {
                "program": {
                    "thing_key": "frontLoadWasher.currentWashingProgramId",
                    "options": [0, 1, 2, 3, 7, 8, 9, 10, 15, 19, 23, 29, 45, 47, 63, 103, 106, 132, 163, 223, 240, 70, 72, 73, 75, 84, 86, 90, 91, 92, 95, 224, 234, 281, 284, 166, 167, 168, 169, 172, 174, 175, 181, 182, 188, 216, 219, 229, 282, 178, 187, 194, 195, 267, 268, 269, 271, 277, 283],
                    "options_translation_keys": ["wash_cotton", "wash_eco", "wash_quick", "wash_mixed", "wash_tub_clean", "wash_sportswear", "wash_spin_only", "wash_rinse_spin", "wash_down_jacket", "wash_kids", "wash_essence_30", "wash_soak", "wash_cold_wash", "wash_mite_removal", "wash_towel", "wash_wool", "wash_warm_care", "wash_stain_removal", "wash_deep_tub_clean", "wash_big", "wash_lint_removal", "wash_dry_mixed", "wash_dry_stain_removal", "wash_dry_wool", "wash_dry_down_jacket", "wash_dry_cotton", "wash_dry_kids", "wash_dry_sportswear", "wash_dry_quick", "wash_dry_5kg", "wash_dry_towel", "wash_dry_big", "wash_dry_mite_removal", "wash_dry_lint_removal", "wash_dry_warm_care", "dry_mixed", "dry_3kg", "dry_wool", "dry_down_jacket", "dry_kids", "dry_mite_removal", "dry_timed", "dry_cotton", "dry_sportswear", "dry_small_items", "dry_towel", "dry_quick", "dry_big", "dry_lint_removal", "care_down_jacket", "care_bedding", "care_baby_clothes", "care_wool", "care_big", "care_cotton", "care_sportswear", "care_air_refresh", "care_mixed", "care_lint_removal"],
                },
                "temperature": {
                    "thing_key": "frontLoadWasher.temperatureLevel",
                    "options": [1, 2, 3, 4, 5, 6],
                    "options_translation_keys": ["cold_water", "20c", "30c", "40c", "60c", "95c"],
                },
                "dehydration_speed": {
                    "thing_key": "frontLoadWasher.dehydrationSpeed",
                    "options": [0, 1, 2, 3, 4, 5, 6],
                    "options_translation_keys": ["no_spin", "400rpm", "600rpm", "800rpm", "1000rpm", "1200rpm", "1400rpm"],
                },
                "water_level": {
                    "thing_key": "frontLoadWasher.waterLevel",
                    "options": [5, 1, 2, 3, 4],
                    "options_translation_keys": ["auto", "l1", "l2", "l3", "l4"],
                },
                "rinse_count": {
                    "thing_key": "frontLoadWasher.rinseCount",
                    "options": [1, 2, 3, 4],
                    "options_translation_keys": ["1_time", "2_times", "3_times", "4_times"],
                },
                "dry_level": {
                    "thing_key": "frontLoadWasher.dryLevel",
                    "options": [0, 1, 2, 3],
                    "options_translation_keys": ["off", "low", "medium", "high"],
                },
            },
            Platform.SWITCH: {
                "power": {
                    "thing_key": "frontLoadWasher.power",
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "night_wash": {"thing_key": "frontLoadWasher.nightWashSwitch"},
                "cycle_memory": {"thing_key": "frontLoadWasher.programMemorySwitch"},
                "fresh_air": {"thing_key": "frontLoadWasher.freshDeodorizationSwitch"},
                "steam_wash": {"thing_key": "frontLoadWasher.steamWashSwitch"},
                "prewash": {"thing_key": "frontLoadWasher.prewashSwitch"},
            },
            Platform.LOCK: {
                "lock": {"thing_key": "childLock.childLockSwitch"},
            },
            Platform.BUTTON: {
                "start": {
                    "module_code": "frontLoadWasher",
                    "action_code": "startPluginWashing",
                    "body": {},
                },
                "pause": {
                    "module_code": "frontLoadWasher",
                    "action_code": "pauseWashing",
                    "body": {},
                },
            },
            Platform.SENSOR: {
                "running_status": {
                    "thing_key": "frontLoadWasher.workStatus",
                    "device_class": SensorDeviceClass.ENUM,
                },
                "work_mode": {"thing_key": "frontLoadWasher.workMode"},
                "remain_time": {
                    "thing_key": "frontLoadWasher.remainingRunningTime",
                    "unit_of_measurement": "min",
                    "state_class": SensorStateClass.MEASUREMENT,
                },
                "error_code": {"thing_key": "frontLoadWasher.errorCode"},
                "mcu_version": {"thing_key": "frontLoadWasher.mcuFunctionVersion"},
                "wash_time_value": {
                    "thing_key": "frontLoadWasher.washTime",
                    "unit_of_measurement": "min",
                },
                "dehydration_time_value": {
                    "thing_key": "frontLoadWasher.dehydrationTime",
                    "unit_of_measurement": "min",
                },
            },
            Platform.BINARY_SENSOR: {
                "door_opened": {
                    "thing_key": "frontLoadWasher.doorState",
                    "value_on": [1, 3],
                },
                "detergent_lack": {"thing_key": "frontLoadWasher.detergentLackStatus"},
                "softener_lack": {"thing_key": "frontLoadWasher.softenerLackStatus"},
                "remote_control": {"thing_key": "frontLoadWasher.remoteControlSwitch"},
                "bucket_water_overheating": {
                    "thing_key": "frontLoadWasher.bucketWaterOverheatingStatus"
                },
            },
        }
    }
}
