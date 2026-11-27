"""Breaks caught: broken glTF output and unsafe or nonfunctional local HTTP commands."""
import base64, http.client, json, sys, tempfile, threading, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from frontierweave.interiors import generate
from frontierweave.adapters import export_gltf
from frontierweave.server import make_server

class AdapterTests(unittest.TestCase):
    def test_export_contains_geometry_and_no_external_assets(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"interior.gltf"
            result=export_gltf(generate("b",42),p)
            self.assertIsNotNone(result,"export must write glTF")
            doc=json.loads(p.read_text())
            self.assertEqual(doc["asset"]["version"],"2.0")
            self.assertGreater(len(doc["nodes"]),4)
            self.assertTrue(doc["buffers"][0]["uri"].startswith("data:application/octet-stream;base64,"))
            data=base64.b64decode(doc["buffers"][0]["uri"].split(",")[1],validate=True)
            self.assertEqual(len(data),doc["buffers"][0]["byteLength"])
            for v in doc["bufferViews"]:
                self.assertLessEqual(v.get("byteOffset",0)+v["byteLength"],len(data))
            self.assertEqual(doc["accessors"][0]["min"],[-0.5,-0.5,-0.5])
            self.assertEqual(doc["accessors"][0]["max"],[0.5,0.5,0.5])

class HTTPTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.server=make_server(Path(self.tmp.name)/"world.sqlite",0)
        self.assertIsNotNone(self.server,"loopback HTTP server required")
        self.thread=threading.Thread(target=self.server.serve_forever,daemon=True)
        self.thread.start()
    def tearDown(self):
        if self.server is not None:
            self.server.shutdown();self.server.server_close();self.thread.join(3)
        self.tmp.cleanup()
    def request(self,method,path,body=None,origin=None,host=None):
        port=self.server.server_port
        conn=http.client.HTTPConnection("127.0.0.1",port,timeout=3)
        headers={"Host":host or f"127.0.0.1:{port}"}
        if origin:headers["Origin"]=origin
        if body is not None:headers["Content-Type"]="application/json"
        conn.request(method,path,body=body,headers=headers)
        r=conn.getresponse();raw=r.read();status=r.status;conn.close()
        return status,raw
    def test_phone_purchase_is_real_and_cross_origin_is_blocked(self):
        command=json.dumps({"app":"business","id":"http-buy","action":"buy","args":{"property":"workshop"}})
        status,raw=self.request("POST","/api/command",command)
        self.assertEqual(status,200)
        self.assertEqual(json.loads(raw)["state"]["cash_cents"],70000)
        status,_=self.request("POST","/api/command",command,origin="https://evil.example")
        self.assertEqual(status,403)
        status,_=self.request("GET","/api/state",host="evil.example")
        self.assertEqual(status,403)
    def test_bad_json_oversize_and_path_traversal_reject(self):
        for body in ["not json","[]",'{"x":"'+("x"*20000)+'"}']:
            status,_=self.request("POST","/api/command",body)
            self.assertIn(status,(400,413))
        status,_=self.request("GET","/../../pyproject.toml")
        self.assertEqual(status,404)
    def test_different_loopback_alias_origin_is_rejected(self):
        status,_=self.request("POST","/api/enter",'{"near":true}',origin=f"http://localhost:{self.server.server_port}")
        self.assertEqual(status,403)
    def test_home_has_selected_menu_and_no_external_script(self):
        status,raw=self.request("GET","/")
        self.assertEqual(status,200)
        text=raw.decode()
        self.assertIn("FrontierWeave",text)
        self.assertIn("师友共筑未来",text)
        self.assertNotIn("<script src=\"http",text)
