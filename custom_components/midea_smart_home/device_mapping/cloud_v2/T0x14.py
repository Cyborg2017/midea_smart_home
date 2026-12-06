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
                "motor_speed": {
                    "thing_key": "electricCurtain.motorSpeed",
                    "options": [1, 2, 3],
                    "options_translation_keys": [
                        "motor_speed_silent",
                        "motor_speed_medium",
                        "motor_speed_fast"
                    ]
                }
            },
            Platform.SWITCH: {
                "motor_reverse": {
                    "thing_key": "electricCurtain.motorReverse"
                },
                "manual_pull_mode": {
                    "thing_key": "electricCurtain.manualPullMode"
                }
            },
            Platform.SENSOR: {
                "curtain_position": {
                    "thing_key": "electricCurtain.currentOpeningPercentage",
                    "unit_of_measurement": PERCENTAGE,
                    "state_class": SensorStateClass.MEASUREMENT
                }
            }
        }
    }
}
