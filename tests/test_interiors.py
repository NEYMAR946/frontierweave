"""Breaks caught: invalid geometry, unstable revisits, sealed rooms and missing dwell."""
import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from frontierweave.interiors import generate, DwellTrigger
from frontierweave.storage import LayoutStore

class InteriorsTests(unittest.TestCase):
    def test_generation_is_stable_and_geometry_is_inside_footprint(self):
        a = generate("building-a", 42)
        self.assertIsNotNone(a, "generator must produce a layout")
        self.assertEqual(a, generate("building-a", 42))
        self.assertEqual(a["schema"], "frontierweave.layout/1")
        rooms = a["rooms"]
        self.assertGreaterEqual(len(rooms), 4)
        for room in rooms:
            x,z,w,d = room["rect"]
            self.assertGreaterEqual(x, 0); self.assertGreaterEqual(z, 0)
            self.assertLessEqual(x+w, 18); self.assertLessEqual(z+d, 14)
            self.assertGreater(w, 0); self.assertGreater(d, 0)
        for i,r in enumerate(rooms):
            x,z,w,d = r["rect"]
            for q in rooms[i+1:]:
                X,Z,W,D = q["rect"]
                self.assertFalse(x < X+W and X < x+w and z < Z+D and Z < z+d)

    def test_every_room_is_reachable_from_outside(self):
        a = generate("b", 7)
        self.assertIsNotNone(a)
        graph = {}
        for door in a["doors"]:
            p,q = door["connects"]
            graph.setdefault(p,set()).add(q); graph.setdefault(q,set()).add(p)
        seen={"outside"}; todo=["outside"]
        while todo:
            for n in graph.get(todo.pop(),set())-seen:
                seen.add(n); todo.append(n)
        self.assertTrue({r["id"] for r in a["rooms"]} <= seen)
        for r in a["rooms"]:
            for f in r["furniture"]:
                x,z,w,d=f["rect"]; rx,rz,rw,rd=r["rect"]
                self.assertGreaterEqual(x,rx); self.assertLessEqual(x+w,rx+rw)
                self.assertGreaterEqual(z,rz); self.assertLessEqual(z+d,rz+rd)
                self.assertTrue(z+d <= r["door"][1]-1 or z >= r["door"][1]+1)

    def test_invalid_footprints_and_untrusted_intents_reject(self):
        for width,depth in [(0,14),(18,-1),(float("nan"),14),(18,float("inf")),(10001,14),(True,14)]:
            with self.subTest(width=width,depth=depth), self.assertRaises(ValueError):
                generate("b", 1, width, depth)
        with self.assertRaises(ValueError):
            generate("b", 1, intents=["bedroom","execute_shell"])

    def test_dwell_requires_continuous_presence_and_resets(self):
        t=DwellTrigger(1000)
        self.assertFalse(t.observe("a",True,0))
        self.assertFalse(t.observe("a",True,999))
        self.assertTrue(t.observe("a",True,1000))
        self.assertFalse(t.observe("a",False,1001))
        self.assertFalse(t.observe("a",True,2000))
        self.assertFalse(t.observe("b",True,2500))
        self.assertTrue(t.observe("b",True,3500))

    def test_layout_persists_and_conflicting_footprint_rejects(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"world.sqlite"
            a=LayoutStore(path).get_or_create("b",42)
            self.assertIsNotNone(a)
            self.assertEqual(LayoutStore(path).get_or_create("b",42),a)
            with self.assertRaises(ValueError):
                LayoutStore(path).get_or_create("b",42,20,14)
