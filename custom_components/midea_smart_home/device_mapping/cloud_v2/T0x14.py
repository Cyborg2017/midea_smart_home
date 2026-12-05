from custom_components.midea_smart_home.device_mapping._common import *

DEVICE_MAPPING = {
    "default": {
        "rationale": ["off", "on"],
        "initial_query": [
            {}
        ],
        "entities": {
            Platform.COVER: {
                "curtain": {
                    "open_value": "open",
                    "close_value": "close",
                    "stop_value": "stop",
                    "position_key": "electricCurtain.currentOpeningPercentage",
                    "device_class": CoverDeviceClass.CURTAIN,
                    "module_code": "electricCurtain",
                    "actions": {
                        "open": "open",
                        "close": "close",
                        "stop": "pause"
                    },
                    "target_position_key": "electricCurtain.targetOpeningPercentage"
                }
            },
            Platform.SELECT: {
                "electricCurtain.motorSpeed": {
                    "translation_key": "motor_speed",
                    "options": [1, 2, 3],
                    "options_translation_keys": [
                        "motor_speed_silent",
                        "motor_speed_medium",
                        "motor_speed_fast"
                    ]
                }
            },
            Platform.SWITCH: {
                "electricCurtain.motorReverse": {
                    "translation_key": "motor_reverse"
                },
                "electricCurtain.manualPullMode": {
                    "translation_key": "manual_pull_mode"
                }
            },
            Platform.SENSOR: {
                "electricCurtain.currentOpeningPercentage": {
                    "translation_key": "curtain_position",
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    }
}
