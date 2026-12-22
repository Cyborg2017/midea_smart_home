"""Regression for the native Meiju COLMO filter maintenance score."""
import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock

from custom_components.midea_smart_home.midea_lib.app_stats import async_query_colmo_filter_score


class TestColmoFilterScore(unittest.IsolatedAsyncioTestCase):
    async def test_uninitialized_filter_maintenance_is_unknown(self):
        cloud = SimpleNamespace(app_plugin_request=AsyncMock(return_value={
            'errCode': 0, 'result': {'isExist': 0},
        }))
        self.assertIsNone(await async_query_colmo_filter_score(cloud, 1, 'serial'))
        cloud.app_plugin_request.assert_awaited_once_with(
            '/jykt/rac-air/filter/isExist', {'deviceId': 1, 'deviceSn': 'serial'},
        )

    async def test_native_initialized_score(self):
        cloud = SimpleNamespace(app_plugin_request=AsyncMock(side_effect=[
            {'errCode': 0, 'result': {'isExist': 1}},
            {'errCode': 0, 'result': {'score': 50}},
        ]))
        self.assertEqual(await async_query_colmo_filter_score(cloud, 1, 'serial'), 50)
        self.assertEqual(cloud.app_plugin_request.await_args.args, (
            '/jykt/rac-air/filter/queryPurifyValue',
            {'deviceId': 1, 'deviceSn': 'serial', 'newPurifyScope': 1},
        ))

    async def test_failed_health_query_is_not_reported_as_a_score(self):
        cloud = SimpleNamespace(app_plugin_request=AsyncMock(return_value={'errCode': 1}))
        with self.assertRaisesRegex(ValueError, 'Missing filter monitoring status'):
            await async_query_colmo_filter_score(cloud, 1, 'serial')


if __name__ == '__main__':
    unittest.main()
