"""Offline checks with synthetic room data and real Home Assistant classes."""

import json
import unittest
from pathlib import Path
from unittest.mock import AsyncMock, MagicMock, patch

from custom_components.smart_gulvvarme import api, config_flow, sensor, values

ROOT = Path(__file__).resolve().parents[1] / "custom_components" / "smart_gulvvarme"


class Checks(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.session = MagicMock()
        self.response = self.session.get.return_value.__aenter__.return_value
        self.response.status = 200
        self.response.json = AsyncMock(return_value=[{"id": "demo"}])

    async def test_get_only(self):
        for building, path in [(None, ""), ("demo", "/demo/rooms")]:
            result = await api.fetch(self.session, "example", building)
            self.assertIn("demo", result)
            self.session.get.assert_called_with(
                "https://api.smart-gulvvarme.dk/v1/buildings" + path,
                headers={"x-api-key": "example"},
                allow_redirects=False,
            )
        self.session.patch.assert_not_called()

    async def test_error_responses(self):
        for code in (301, 401, 403, 429, 500):
            self.response.status = code
            with self.assertRaises(
                api.InvalidKey if code in (401, 403) else api.ApiError
            ):
                await api.fetch(self.session, "example")
        self.response.status = 200
        for bad in [None, {}, [{}], [{"id": ""}]]:
            self.response.json.return_value = bad
            with self.assertRaises(api.ApiError):
                await api.fetch(self.session, "example")

    async def test_flow(self):
        flow = config_flow.SmartFlow()
        flow.hass = MagicMock()
        with patch.object(
            config_flow, "async_get_clientsession", return_value=self.session
        ):
            result = await flow.async_step_user({"api_key": "example"})
            self.assertEqual(result["step_id"], "building")
            self.response.status = 403
            result = await flow.async_step_user({"api_key": "example"})
            self.assertEqual(result["errors"]["base"], "invalid_auth")

    async def test_discovery(self):
        entry = MagicMock()
        entry.data = {"building": "demo"}
        c = entry.runtime_data
        c.data = {"a": {"name": "Room", "current_temperature": 20}}
        c.last_update_success = True
        entities = []
        await sensor.async_setup_entry(None, entry, entities.extend)
        self.assertEqual(len(entities), 8)
        self.assertEqual(entities[0].native_value, 20)
        c.data["b"] = {"name": "Room"}
        callback = c.async_add_listener.call_args.args[0]
        callback()
        callback()
        self.assertEqual(len(entities), 16)
        self.assertEqual(len({e.unique_id for e in entities}), 16)
        c.data.clear()
        self.assertFalse(entities[0].available)

    def test_readings(self):
        room = {
            "power": 0.35,
            "current_temperature": 0,
            "sensor": {"humidity": 41, "batt": 0, "timestamp": "2026-01-01T10:00:00Z"},
        }
        self.assertEqual(
            [
                values.reading(room, k)
                for k in (
                    "power",
                    "current_temperature",
                    "current_humidity",
                    "batt",
                    "rssi",
                )
            ],
            [35, 0, 41, 0, None],
        )
        self.assertIsNotNone(values.reading(room, "timestamp").tzinfo)
        for key in sensor.FIELDS:
            self.assertIsNone(values.reading({"sensor": None}, key))

    def test_files(self):
        for path in ROOT.rglob("*.json"):
            json.loads(path.read_text())
        self.assertEqual(
            json.loads((ROOT / "strings.json").read_text()),
            json.loads((ROOT / "translations/en.json").read_text()),
        )
