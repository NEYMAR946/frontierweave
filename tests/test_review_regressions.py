"""Release regressions: interrupted/client-shared dwell and missing packaged UI."""
import http.client
import json
import sys
import tempfile
import threading
import unittest
from importlib.resources import files
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from frontierweave.server import make_server
from frontierweave.interiors import generate
from frontierweave.adapters import export_gltf


class PresenceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.server = make_server(Path(self.tmp.name) / "world.sqlite", 0)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(3)
        self.tmp.cleanup()

    def enter(self, now, session="legacy", near=True):
        with patch("frontierweave.server.time.monotonic", return_value=now):
            conn = http.client.HTTPConnection("127.0.0.1", self.server.server_port, timeout=3)
            conn.request("POST", "/api/enter", json.dumps({"near": near}),
                         {"Content-Type": "application/json", "X-FrontierWeave-Session": session})
            response = conn.getresponse()
            data = json.loads(response.read())
            conn.close()
            self.assertEqual(response.status, 200, data)
            return data["ready"]

    def test_silence_resets_dwell_then_continuous_presence_succeeds(self):
        self.assertFalse(self.enter(0))
        self.assertFalse(self.enter(60), "a closed or silent page must not retain continuous dwell")
        for now in (60.5, 61, 61.5):
            self.assertFalse(self.enter(now))
        self.assertTrue(self.enter(62))

    def test_new_browser_visit_cannot_inherit_another_visits_dwell(self):
        for now in (0, .5, 1, 1.5):
            self.assertFalse(self.enter(now, "visit-a"))
        self.assertFalse(self.enter(2, "visit-b"), "a new visit needs its own two seconds")
        self.assertTrue(self.enter(2, "visit-a"))
        for now in (2.5, 3, 3.5):
            self.assertFalse(self.enter(now, "visit-b"))
        self.assertTrue(self.enter(4, "visit-b"))

    def test_explicit_leave_resets_dwell(self):
        self.assertFalse(self.enter(0))
        self.assertFalse(self.enter(.5))
        self.assertFalse(self.enter(1, near=False))
        for now in (1.25, 1.75, 2.25, 2.75):
            self.assertFalse(self.enter(now))
        self.assertTrue(self.enter(3.25))


class PackageTests(unittest.TestCase):
    def test_ui_assets_are_available_as_package_resources(self):
        for name in ("index.html", "app.js", "style.css"):
            with self.subTest(name=name):
                asset = files("frontierweave").joinpath("web", name)
                self.assertTrue(asset.is_file(), f"{name} must ship with the installed package")
                self.assertGreater(len(asset.read_bytes()), 0)


class AdditionalReviewTests(unittest.TestCase):
    def test_export_preserves_off_centre_room_door(self):
        layout = generate("off-centre", 42)
        room = layout["rooms"][0]
        room["door"][0] = room["rect"][0] + 1.25
        with tempfile.TemporaryDirectory() as folder:
            doc = export_gltf(layout, Path(folder) / "layout.gltf")
        nodes = {node["name"]: node for node in doc["nodes"]}
        left = nodes[room["id"] + "-door-left"]
        right = nodes[room["id"] + "-door-right"]
        self.assertAlmostEqual(left["translation"][0] + left["scale"][0] / 2, room["door"][0] - .5)
        self.assertAlmostEqual(right["translation"][0] - right["scale"][0] / 2, room["door"][0] + .5)

