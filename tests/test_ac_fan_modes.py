"""Regression for stepless AC fan speeds reported by default Lua mappings."""
import asyncio
import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock

from homeassistant.const import Platform

from custom_components.midea_smart_home.climate import MideaClimateEntity
from custom_components.midea_smart_home.device_mapping import get_device_mapping


class TestAcFanModes(unittest.TestCase):
    def test_default_and_central_ac_climate_report_stepless_fan_speed(self):
        for category in ('', 'central-air-conditioner'):
            with self.subTest(category=category):
                mapping = get_device_mapping(0xAC, '', '', category)
                coordinator = SimpleNamespace(
                    data={'power': 'on', 'mode': 'fan', 'wind_speed': 45},
                    hass=SimpleNamespace(data={}),
                    brand='Midea',
                    connection_type='cloud_v1' if category else 'lan',
                    async_set_controls=AsyncMock(),
                )
                climate = MideaClimateEntity(
                    coordinator, 1, '0xac', '', '', 'AC', 'air_conditioner',
                    mapping['entities'][Platform.CLIMATE]['air_conditioner'],
                    mapping['rationale'],
                )
                for speed in (1, 20, 40, 45, 80, 99, 100, 102):
                    with self.subTest(speed=speed):
                        coordinator.data['wind_speed'] = speed
                        self.assertEqual(climate.fan_mode, str(speed))
                self.assertEqual(climate.fan_modes, [str(speed) for speed in range(1, 101)] + ['102'])
                asyncio.run(climate.async_set_fan_mode('45'))
                coordinator.async_set_controls.assert_awaited_once_with({'wind_speed': 45})


if __name__ == '__main__':
    unittest.main()
