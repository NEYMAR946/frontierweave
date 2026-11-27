"""Create/verify an immutable manifest of exact Git blob bytes; excludes itself."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def snapshot(excludes):
    paths = git("ls-tree", "-rz", "--name-only", "HEAD").decode("utf-8").split("\0")
    return {path: hashlib.sha256(git("show", "HEAD:" + path)).hexdigest()
            for path in paths if path and path not in excludes}


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--generate")
    mode.add_argument("--verify")
    args = parser.parse_args()
    target = Path(args.generate or args.verify).resolve()
    relative = target.relative_to(ROOT).as_posix()
    if args.generate:
        data = {"schema": "frontierweave.release-source/1", "local_source_commit": git("rev-parse", "HEAD").decode().strip(),
                "scope": "Exact HEAD Git blob bytes; this manifest excludes itself. Verify against the published HEAD content.",
                "excludes": [relative], "files": snapshot([relative])}
        with target.open("x", encoding="utf-8", newline="\n") as stream:
            json.dump(data, stream, indent=2, sort_keys=True)
    else:
        data = json.loads(target.read_text(encoding="utf-8"))
        assert data["schema"] == "frontierweave.release-source/1"
        assert data["excludes"] == [relative], "only the manifest itself may be excluded"
        assert snapshot([relative]) == data["files"], "tracked file set or bytes differ from release manifest"
    print(json.dumps({"passed": True, "files": len(data["files"]), "manifest_sha256": hashlib.sha256(target.read_bytes()).hexdigest()}))


if __name__ == "__main__":
    main()

