"""Local demo only. Bind loopback and reject cross-origin/DNS-rebinding writes."""
import json, re, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from importlib.resources import files
from .economy import Economy
from .phone import Phone
from .interiors import DwellTrigger
from .storage import LayoutStore

def make_server(db_path,port=0):
    economy=Economy(db_path);phone=Phone(economy);layouts=LayoutStore(db_path)
    presence={};lock=threading.Lock();current={"layout":None}
    web=files("frontierweave").joinpath("web")
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args):pass
        def send(self,status,data,kind="application/json"):
            body=json.dumps(data,ensure_ascii=False).encode() if kind=="application/json" else data
            self.send_response(status);self.send_header("Content-Type",kind+"; charset=utf-8")
            self.send_header("Content-Length",str(len(body)))
            self.send_header("X-Content-Type-Options","nosniff")
            self.send_header("Content-Security-Policy","default-src 'self'; script-src 'self'; style-src 'self'; connect-src 'self'; frame-ancestors 'none'")
            self.end_headers();self.wfile.write(body)
        def allowed(self):
            hosts={f"127.0.0.1:{self.server.server_port}",f"localhost:{self.server.server_port}"}
            if self.headers.get("Host") not in hosts:return False
            origin=self.headers.get("Origin")
            return origin is None or origin=="http://"+self.headers["Host"]
        def do_GET(self):
            if not self.allowed():self.send(403,{"error":"local origin required"});return
            if self.path=="/api/state":self.send(200,economy.state())
            elif self.path=="/api/layout":
                self.send(200,current["layout"]) if current["layout"] else self.send(404,{"error":"approach the entrance first"})
            elif self.path in {"/","/app.js","/style.css"}:
                file={" /":"index.html","/":"index.html","/app.js":"app.js","/style.css":"style.css"}[self.path]
                kind="text/html" if self.path=="/" else ("text/javascript" if self.path.endswith(".js") else "text/css")
                self.send(200,web.joinpath(file).read_bytes(),kind)
            else:self.send(404,{"error":"not found"})
        def do_POST(self):
            if not self.allowed():self.send(403,{"error":"local origin required"});return
            try:
                length=int(self.headers.get("Content-Length","0"))
                if not 0<length<=16384:
                    self.send(413,{"error":"body must be 1..16384 bytes"});return
                if self.headers.get_content_type()!="application/json":raise ValueError("JSON required")
                data=json.loads(self.rfile.read(length))
                if not isinstance(data,dict):raise ValueError("JSON object required")
                if self.path=="/api/command":
                    if set(data)!={"app","id","action","args"}:raise ValueError("invalid command envelope")
                    result=phone.dispatch(data["app"],data["id"],data["action"],data["args"])
                elif self.path=="/api/enter":
                    if set(data)!={"near"} or not isinstance(data["near"],bool):raise ValueError("boolean near required")
                    session=self.headers.get("X-FrontierWeave-Session","legacy")
                    if not re.fullmatch(r"[A-Za-z0-9_-]{1,128}",session):raise ValueError("bounded visit id required")
                    with lock:
                        now=time.monotonic()*1000
                        # A silent/closed page cannot accumulate continuous presence.
                        for key in [key for key,(_,last) in presence.items() if now-last>1000]:
                            del presence[key]
                        if not data["near"]:
                            presence.pop(session,None);ready=False
                        else:
                            if session not in presence:
                                if len(presence)>=128:raise ValueError("active visit limit reached")
                                presence[session]=(DwellTrigger(),now)
                            trigger,_=presence[session]
                            ready=trigger.observe("demo-building",True,now)
                            presence[session]=(trigger,now)
                        if ready:current["layout"]=layouts.get_or_create("demo-building",42)
                        result={"ready":ready,"layout":current["layout"] if ready else None}
                else:
                    self.send(404,{"error":"not found"});return
                self.send(200,result)
            except (ValueError,TypeError,KeyError,UnicodeError) as e:
                self.send(400,{"error":str(e)})
    server=ThreadingHTTPServer(("127.0.0.1",port),Handler);server.daemon_threads=True
    return server
