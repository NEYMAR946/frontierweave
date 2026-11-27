"""No-install local entry point; run from any current directory."""
import argparse, hashlib, io, json, re, statistics, sys, tempfile, time, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/"src"))
from frontierweave.interiors import generate
from frontierweave.storage import LayoutStore
from frontierweave.economy import Economy
from frontierweave.phone import Phone
from frontierweave.adapters import export_gltf

def verify(label):
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,64}",label):raise ValueError("simple log label required")
    folder=ROOT/"evidence/tests";folder.mkdir(parents=True,exist_ok=True)
    log=folder/(label+".log")
    if log.exists():raise ValueError("evidence log already exists; use a new label")
    stream=io.StringIO();start=time.perf_counter()
    suite=unittest.defaultTestLoader.discover(str(ROOT/"tests"))
    result=unittest.TextTestRunner(stream=stream,verbosity=2).run(suite)
    output=stream.getvalue().replace(str(ROOT),"<project>")
    log.write_text(output,encoding="utf8")
    receipt={"tests":result.testsRun,"failures":len(result.failures),"errors":len(result.errors),
             "passed":result.wasSuccessful(),"elapsed_seconds":round(time.perf_counter()-start,4),
             "python":sys.version.split()[0],"log_sha256":hashlib.sha256(log.read_bytes()).hexdigest()}
    log.with_suffix(".json").write_text(json.dumps(receipt,indent=2),encoding="utf8")
    print(output);print(json.dumps(receipt));return 0 if result.wasSuccessful() else 1

def demo(out):
    folder=Path(out);folder.mkdir(parents=True,exist_ok=False)
    db=folder/"world.sqlite";layout=LayoutStore(db).get_or_create("demo-building",42)
    assert LayoutStore(db).get_or_create("demo-building",42)==layout
    e=Economy(db);p=Phone(e)
    results=[p.dispatch("business","demo-buy","buy",{"property":"workshop"}),
             p.dispatch("business","demo-produce","produce",{"ticks":1}),
             p.dispatch("business","demo-sell","sell",{"units":1})]
    assert e.state()["cash_cents"]==70400
    replay=e.execute("demo-buy","buy",{"property":"workshop"})
    assert replay["replayed"] and e.state()["cash_cents"]==70400
    (folder/"layout.json").write_text(json.dumps(layout,indent=2),encoding="utf8")
    export_gltf(layout,folder/"interior.gltf")
    receipt={"scenario":"interior-revisit-and-phone-business/1","seed":42,"rooms":len(layout["rooms"]),
             "economy_commands":results,"final_state":e.state(),"restart_layout_equal":True,"replay_did_not_debit":True,
             "inference_executed":False,"gpu_tested":False,"gltf_validation":"structural tests only"}
    (folder/"result.json").write_text(json.dumps(receipt,indent=2),encoding="utf8")
    print(json.dumps(receipt,indent=2))
    return 0

def bench(out):
    path=Path(out)
    if path.exists():raise ValueError("benchmark receipt already exists")
    samples=[]
    for seed in range(200):
        start=time.perf_counter();generate("bench",seed);samples.append((time.perf_counter()-start)*1000)
    samples.sort()
    result={"workload":"200 independent 18x14m procedural layouts","python":sys.version.split()[0],
            "samples":200,"p50_ms":statistics.median(samples),"p95_ms":samples[189],"max_ms":max(samples),
            "gpu_tested":False,"ai_inference_executed":False,"target_6700xt_validated":False}
    path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(result,indent=2),encoding="utf8")
    print(json.dumps(result,indent=2));return 0

if __name__=="__main__":
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest="command",required=True)
    v=sub.add_parser("verify");v.add_argument("--label",required=True)
    d=sub.add_parser("demo");d.add_argument("--out",required=True)
    b=sub.add_parser("bench");b.add_argument("--out",required=True)
    s=sub.add_parser("serve");s.add_argument("--port",type=int,default=8769);s.add_argument("--db",default=str(ROOT/"evidence/local/demo.sqlite"))
    a=p.parse_args()
    if a.command=="verify":raise SystemExit(verify(a.label))
    if a.command=="demo":raise SystemExit(demo(a.out))
    if a.command=="bench":raise SystemExit(bench(a.out))
    from frontierweave.server import make_server
    server=make_server(a.db,a.port)
    print(f"FrontierWeave local demo: http://127.0.0.1:{server.server_port}",flush=True)
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.server_close()
