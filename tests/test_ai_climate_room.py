"""Regression tests for the Meiju room-level AI climate API."""
import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock

from custom_components.midea_smart_home.midea_lib.cloud import MeijuCloud


class TestAiClimateRoom(unittest.IsolatedAsyncioTestCase):
    async def test_room_metadata_preserved_from_meiju(self):
        room_info = {'homeList': [{'homegroupId': 123, 'name': 'Home', 'roomList': [
            {'roomId': 'room-a', 'name': 'Room', 'applianceList': [{'applianceCode': 1, 'type': '0xAC', 'name': 'AC'}]},
        ]}]}
        cloud = SimpleNamespace(_api_request=AsyncMock(return_value=room_info), _home_group_map={})
        appliances = await MeijuCloud.list_appliances(cloud, None)
        self.assertEqual(appliances[1]['home_id'], 123)
        self.assertEqual(appliances[1]['room_id'], 'room-a')
        self.assertEqual(appliances[1]['room_name'], 'Room')
        self.assertEqual(cloud._home_group_map[1], 123)

    async def test_room_ai_status_reads_native_api_response(self):
        cloud = SimpleNamespace(app_plugin_request=AsyncMock(side_effect=[
            {'errCode': 0, 'result': 0}, {'errCode': '0', 'result': 1},
            {'errCode': 0, 'result': None}, {'errCode': 1},
        ]))
        self.assertIs(await MeijuCloud.query_ai_climate(cloud, 123, 'room-a'), False)
        self.assertIs(await MeijuCloud.query_ai_climate(cloud, 123, 'room-a'), True)
        self.assertEqual(cloud.app_plugin_request.await_args.args, (
            '/jykt/rac-ai-air/room/robot/status', {'homeGroupId': 123, 'roomId': 'room-a'},
        ))
        with self.assertRaises(ValueError):
            await MeijuCloud.query_ai_climate(cloud, 123, 'room-a')
        with self.assertRaises(ValueError):
            await MeijuCloud.query_ai_climate(cloud, 123, 'room-a')



if __name__ == '__main__':
    unittest.main()
