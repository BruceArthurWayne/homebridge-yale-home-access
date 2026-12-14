"""Offline contract tests with a minimal HA stand-in."""
import asyncio
import json
import runpy
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
COMPONENT = ROOT / "custom_components/yale_access_demo"


class DemoTests(unittest.TestCase):
    def setUp(self):
        modules = {
            "homeassistant.components.sensor": SimpleNamespace(
                SensorEntity=object, SensorDeviceClass=SimpleNamespace(BATTERY="battery")
            ),
            "homeassistant.const": SimpleNamespace(PERCENTAGE="%"),
        }
        with patch.dict(sys.modules, modules):
            platform = runpy.run_path(str(COMPONENT / "sensor.py"))
            entities = []
            asyncio.run(platform["async_setup_platform"](None, {}, entities.extend))
        self.assertEqual(len(entities), 24)
        self.assertEqual(len({e._attr_unique_id for e in entities}), 24)
        self.assertTrue(all(not e._attr_should_poll for e in entities))
        self.values = {e._attr_name: e._attr_native_value for e in entities}

    def test_access(self):
        self.assertEqual(self.values["Yale demo Front result"], "Granted")
        self.assertEqual(self.values["Yale demo Front method"], "Keypad")
        self.assertEqual(self.values["Yale demo Rear result"], "Denied")
        self.assertEqual(self.values["Yale demo Rear lock"], "Locked")
        self.assertIsNone(self.values["Yale demo Rear guest"])

    def test_missing_and_low(self):
        self.assertEqual(self.values["Yale demo Rear battery"], 12)
        self.assertTrue(all(v is None for k, v in self.values.items() if "Spare" in k))

    def test_dashboard(self):
        dashboard = json.loads((ROOT / "dashboards/simulation.yaml").read_text())
        rows = [row for card in dashboard["views"][0]["cards"]
                for row in card.get("entities", [])]
        expected = {"sensor." + name.lower().replace(" ", "_") for name in self.values}
        self.assertCountEqual([row["entity"] for row in rows], expected)
        self.assertTrue(all(row["tap_action"]["action"] == "none" for row in rows))
        self.assertEqual(json.loads((COMPONENT / "manifest.json").read_text())["domain"],
                         COMPONENT.name)


if __name__ == "__main__":
    unittest.main()
