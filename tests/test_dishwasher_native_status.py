"""Read the exact dishwasher program settings without adding control commands."""
import unittest
from types import SimpleNamespace

from homeassistant.const import Platform
from custom_components.midea_smart_home.device_mapping import get_device_mapping
from custom_components.midea_smart_home.sensor import MideaSensorEntity


class TestDishwasherNativeStatus(unittest.TestCase):
    def test_model_preserves_program_controls_and_reports_raw_states(self):
        generic = get_device_mapping(0xE1, '', '', 'dishwasher')
        model = get_device_mapping(0xE1, '', '76000025', 'dishwasher')
        self.assertEqual(model['entities'][Platform.SWITCH], generic['entities'][Platform.SWITCH])
        self.assertEqual(model['entities'][Platform.SELECT], generic['entities'][Platform.SELECT])
        data = {'diy_flag': 0, 'diy_main_wash': 0, 'diy_piao_wash': 0, 'diy_times': 0,
                'waterswitch': 0, 'dry_step_switch': 1, 'airswitch': 0, 'dryswitch': 0}
        coordinator = SimpleNamespace(
            data=data, device=SimpleNamespace(available=True), last_update_success=True,
            hass=SimpleNamespace(data={}), brand='Midea', connection_type='cloud_v1',
        )
        for key, value in data.items():
            with self.subTest(key=key):
                config = model['entities'][Platform.SENSOR][key]
                sensor = MideaSensorEntity(
                    coordinator, 1, '0xe1', '', '76000025', 'Dishwasher', key, key,
                    config.get('device_class'), config.get('unit_of_measurement'),
                    config=config,
                )
                self.assertEqual(sensor.native_value, value)
                self.assertNotIn(key, generic['entities'][Platform.SENSOR])


if __name__ == '__main__':
    unittest.main()
