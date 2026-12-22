"""The CX916 Meiju temperature selector uses a 35–65 °C range."""
import unittest
from types import SimpleNamespace

from homeassistant.const import Platform
from custom_components.midea_smart_home.device_mapping import get_device_mapping
from custom_components.midea_smart_home.water_heater import MideaWaterHeaterEntity


class TestCx916TemperatureRange(unittest.TestCase):
    def test_cx916_range_does_not_change_related_model_or_encoding(self):
        models = {'511CX916': 35, '511018ZV': 32}
        for sn8, minimum in models.items():
            with self.subTest(sn8=sn8):
                mapping = get_device_mapping(0xE3, '', sn8, 'gas-water-heater')
                config = mapping['entities'][Platform.WATER_HEATER]['water_heater']
                coordinator = SimpleNamespace(
                    data={'power': 'on', 'temperature_half': 60.0, 'out_water_tem_half': 16.0},
                    hass=SimpleNamespace(data={}), brand='Midea', connection_type='cloud_v1',
                )
                heater = MideaWaterHeaterEntity(
                    coordinator, 1, '0xe3', '', sn8, 'Water heater', 'water_heater',
                    config, mapping['rationale'],
                )
                self.assertEqual(heater.min_temp, minimum)
                self.assertEqual(heater.max_temp, 65)
                self.assertEqual(config['target_temperature'], 'temperature_half')
                self.assertEqual(config['precision'], 0.5)
                self.assertEqual(mapping['calculate']['set'][0]['rvalue'], 'int(float([temperature_half]) * 2)')


if __name__ == '__main__':
    unittest.main()
