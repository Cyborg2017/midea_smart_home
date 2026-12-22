"""Read-only status coverage for the CX916 gas water heater."""
import unittest
from types import SimpleNamespace

from homeassistant.const import Platform
from custom_components.midea_smart_home.device_mapping import get_device_mapping
from custom_components.midea_smart_home.sensor import MideaSensorEntity


class TestCx916NativeStatus(unittest.TestCase):
    def test_observed_native_status_is_added_without_changing_controls(self):
        generic = get_device_mapping(0xE3, '', '511018ZV', '')
        model = get_device_mapping(0xE3, '', '511CX916', '')
        self.assertEqual(model['entities'][Platform.SWITCH], generic['entities'][Platform.SWITCH])
        self.assertEqual(model['entities'][Platform.WATER_HEATER], generic['entities'][Platform.WATER_HEATER])
        self.assertIn({'status'}, model['polling_query'])
        data = {'mode': 'shower', 'power_level': 0, 'type_machine': 20, 'capacity': 1,
                'change_litre': 16, 'safe': 'off', 'cold_water_ai': 'off', 'error_code': 'none'}
        coordinator = SimpleNamespace(
            data=data, device=SimpleNamespace(available=True), last_update_success=True,
            hass=SimpleNamespace(data={}), brand='Midea', connection_type='cloud_v1',
        )
        for key, value in data.items():
            with self.subTest(key=key):
                config = model['entities'][Platform.SENSOR][key]
                sensor = MideaSensorEntity(
                    coordinator, 1, '0xe3', '', '511CX916', 'Water heater', key, key,
                    config.get('device_class'), config.get('unit_of_measurement'),
                    config=config,
                )
                self.assertEqual(sensor.native_value, value)
                self.assertNotIn(key, generic['entities'][Platform.SENSOR])


if __name__ == '__main__':
    unittest.main()
