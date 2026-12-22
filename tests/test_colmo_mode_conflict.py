"""Native COLMO mode-conflict telemetry is independent of HA's chosen HVAC modes."""
import unittest
from types import SimpleNamespace

from homeassistant.const import EntityCategory, Platform

from custom_components.midea_smart_home.binary_sensor import MideaBinarySensorEntity
from custom_components.midea_smart_home.device_mapping import get_device_mapping


class TestModeConflict(unittest.TestCase):
    def test_native_field_is_exposed_in_both_existing_mapping_categories(self):
        for sn8 in ('22396963', '22396965', '22396969'):
            for category in ('', 'central-air-conditioner'):
                with self.subTest(sn8=sn8, category=category):
                    base = get_device_mapping(0xAC, '', '', category)
                    specific = get_device_mapping(0xAC, '', sn8, category)
                    for platform, entities in base['entities'].items():
                        for key, entity in entities.items():
                            self.assertEqual(specific['entities'][platform][key], entity)
                    self.assertNotIn('mode_conflict', base['entities'].get(Platform.BINARY_SENSOR, {}))
                    self.assertIn({'run_status'}, specific['initial_query'])
                    self.assertIn({'run_status'}, specific['polling_query'])
                    config = specific['entities'][Platform.BINARY_SENSOR]['mode_conflict']
                    coordinator = SimpleNamespace(
                        data={}, last_update_success=True,
                        device=SimpleNamespace(available=True),
                        hass=SimpleNamespace(data={}), connection_type='cloud_v1',
                    )
                    sensor = MideaBinarySensorEntity(
                        coordinator, 1, '0xac', '', sn8, 'AC', 'mode_conflict',
                        config['device_class'], config['rationale'], config=config,
                    )
                    self.assertEqual(sensor.entity_category, EntityCategory.DIAGNOSTIC)
                    self.assertIsNone(sensor.is_on)
                    coordinator.data['mode_conflict'] = 0
                    self.assertIs(sensor.is_on, False)
                    coordinator.data['mode_conflict'] = 1
                    self.assertIs(sensor.is_on, True)
                    coordinator.data['mode_conflict'] = 2
                    self.assertIsNone(sensor.is_on)


if __name__ == '__main__':
    unittest.main()
