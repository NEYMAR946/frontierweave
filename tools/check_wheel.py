"""Build and install a real wheel in temporary directories, then serve its UI."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def main(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=False)
    logs = []
    stages = {}
    passed = False
    with tempfile.TemporaryDirectory() as temporary:
        scratch = Path(temporary)
        source = scratch / "source"
        source.mkdir()
        for name in ("pyproject.toml", "LICENSE"):
            shutil.copyfile(ROOT / name, source / name)
        shutil.copytree(ROOT / "src", source / "src", ignore=shutil.ignore_patterns("__pycache__"))
        env = dict(os.environ, PIP_CONFIG_FILE=os.devnull, PIP_INDEX_URL="https://pypi.org/simple", PIP_EXTRA_INDEX_URL="")
        def run(stage, command):
            result = subprocess.run(command, cwd=scratch, env=env, capture_output=True, text=True, timeout=180)
            stages[stage] = result.returncode
            logs.append(stage + "\n" + result.stdout + result.stderr)
            return result.returncode == 0
        built = run("build", [sys.executable, "-m", "pip", "--disable-pip-version-check", "wheel",
                             "--no-deps", "--no-cache-dir", "--wheel-dir", str(scratch / "dist"), str(source)])
        wheel = next((scratch / "dist").glob("*.whl"), None) if built else None
        wheel_sha = None
        if wheel:
            wheel_sha = hashlib.sha256(wheel.read_bytes()).hexdigest()
            shutil.copyfile(wheel, out / wheel.name)
            target = scratch / "installed"
            installed = run("install", [sys.executable, "-m", "pip", "--disable-pip-version-check", "install",
                                       "--no-deps", "--no-index", "--target", str(target), str(wheel)])
            if installed:
                smoke = """import sys,tempfile,threading,http.client
from pathlib import Path
sys.path.insert(0,sys.argv[1])
import frontierweave
from frontierweave.server import make_server
assert Path(frontierweave.__file__).resolve().is_relative_to(Path(sys.argv[1]).resolve())
with tempfile.TemporaryDirectory() as folder:
    server=make_server(Path(folder)/"world.sqlite",0)
    thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
    try:
        for path in ("/","/app.js","/style.css","/api/state"):
            conn=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=3)
            conn.request("GET",path);response=conn.getresponse();body=response.read();conn.close()
            assert response.status==200 and body,(path,response.status)
    finally:
        server.shutdown();server.server_close();thread.join(3)
print("installed-wheel-ui-ok: / /app.js /style.css /api/state")
"""
                passed = run("installed_http", [sys.executable, "-I", "-B", "-c", smoke, str(target)])
        log = "\n".join(logs).replace(str(ROOT), "<project>").replace(str(scratch), "<temporary>").replace(str(Path.home()), "<home>")
    (out / "wheel-smoke.log").write_text(log, encoding="utf-8")
    receipt = {"passed": passed, "stages": stages, "python": sys.version.split()[0],
               "wheel_sha256": wheel_sha, "source_tree_imported": False,
               "routes": ["/", "/app.js", "/style.css", "/api/state"],
               "log_sha256": hashlib.sha256((out / "wheel-smoke.log").read_bytes()).hexdigest()}
    (out / "wheel-smoke.json").write_text(json.dumps(receipt, indent=2), encoding="utf-8")
    print(json.dumps(receipt))
    return 0 if passed else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    raise SystemExit(main(parser.parse_args().out))

