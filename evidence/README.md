# Evidence
Current publication source check: `python tools/check_release.py --verify evidence/PUBLISH_SOURCE_MANIFEST_20261128.json`.
The 20261127 manifest and review report describe the prior release. They remain historical evidence; use the current manifest for this updated tree. Documentation updates do not imply new runtime capabilities.

Reproduce with `python run.py verify --label UNIQUE`, `python run.py demo --out NEW_DIRECTORY` and `python run.py bench --out NEW_FILE.json`.
Verification writes a full test log and JSON receipt with Python version, counts, elapsed time and log SHA256. Demo writes layout, embedded original glTF, command results and a disposable SQLite world. Benchmark reports only CPU procedural generation.
Public evidence must omit usernames, full machine paths, credentials and personal saves. Local worlds under evidence/local are ignored.
A passed structural export test is not official glTF conformance or live engine acceptance. A local run is not GPU acceptance, CI execution or publication.
