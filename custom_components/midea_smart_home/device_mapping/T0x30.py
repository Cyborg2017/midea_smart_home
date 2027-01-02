from custom_components.midea_smart_home.device_mapping._common import *

DEVICE_MAPPING = {
    "default": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.BUTTON: {
                "feed": {
                    "command": {"sub_cmd": "feed", "food": 1, "is_voice": "off"}
                },
                "feed_voice": {
                    "command": {"sub_cmd": "feed", "food": 1, "is_voice": "on"}
                },
                "voice_play": {
                    "command": {"sub_cmd": "voice", "voice_type": "play"}
                },
                "voice_record_start": {
                    "command": {"sub_cmd": "voice", "voice_type": "start"}
                },
                "voice_record_stop": {
                    "command": {"sub_cmd": "voice", "voice_type": "end"}
                }
            },
            Platform.NUMBER: {
                "feed_food": {
                    "min": 1,
                    "max": 39,
                    "step": 1,
                    "mode": "box",
                    "status_key": "food",
                    "command": {"sub_cmd": "feed", "food": "{value}", "is_voice": "off"}
                }
            },
            Platform.SENSOR: {
                "battery_pencent": {
                    "state_class": SensorStateClass.MEASUREMENT,
                    "unit_of_measurement": PERCENTAGE
                },
                "battery_status": {
                    "device_class": SensorDeviceClass.ENUM,
                    "options": ["low", "ok"]
                },
                "feed_status": {
                    "device_class": SensorDeviceClass.ENUM,
                    "options": ["none", "ing", "over"]
                },
                "has_voice": {
                    "device_class": SensorDeviceClass.ENUM,
                    "options": ["no", "yes"]
                },
                "voice_sec": {
                    "device_class": SensorDeviceClass.DURATION,
                    "unit_of_measurement": UnitOfTime.SECONDS,
                    "state_class": SensorStateClass.MEASUREMENT
                },
                "voice_status": {
                    "device_class": SensorDeviceClass.ENUM,
                    "options": ["success", "adding", "playing"]
                }
            }
        }
    }
}
