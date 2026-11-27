# FrontierWeave Foundation Implementation Plan
> **For agentic workers:** Use superpowers:executing-plans in this session; one fresh whole-project reviewer after implementation.
**Goal:** Two runnable reference MVPs plus truthful open-source launch materials.
**Architecture:** Engine-neutral Python core, SQLite transactions, original assets, loopback browser demo, glTF export.
**Tech Stack:** Python 3.11+ standard library, SQLite, HTML/CSS/JavaScript.
**Spec:** ../specs/2026-11-25-foundation-design.md
## Global Constraints
Founder RPF; 关键事业 wording retained; no leaked code or commercial assets; no fabricated percentages; GPU target and observed hardware separated.
## Review Focus
Invalid/nonfinite dimensions; stale footprint; insufficient-resource rollback; concurrent idempotency; cross-origin local API calls.
## Task 1: Interior reference loop
Files: src/frontierweave/interiors.py, storage.py, adapters.py; tests/test_interiors.py.
Consumes stable building id/seed/metres. Produces versioned layout with rooms, hall, door graph and furniture.
- [ ] Write and run failing tests for deterministic generation, nonoverlap, connected doors, invalid inputs, dwell reset and SQLite reopen.
- [ ] Implement generator, constrained intent validation, storage and original geometry export.
- [ ] Run full suite and retain output.
## Task 2: Economy and phone loop
Files: economy.py, phone.py; tests/test_economy.py.
Consumes command_id/action/args. Produces persisted state and replay-aware result.
- [ ] Write/run failing tests for exact cents, shortage/ownership validation, atomic rollback, replay conflict, concurrency and app allowlist.
- [ ] Implement local single-world economy and phone business app.
- [ ] Run full suite and retain output.
## Task 3: Reviewable launch
Files: run.py, web/, docs/, module contracts, bilingual README/MANIFESTO, contribution and issue templates.
- [ ] Add loopback demo and meaningful HTTP integration tests.
- [ ] Run tests/demo/bench and save logs, outputs and hashes.
- [ ] Add source and license research, target hardware procedure and truthful status.
- [ ] Independent final review; fix important findings with failing regression tests.
- [ ] Commit clean local repository; attempt only exact authorized new-repository publication with available authenticated tools.
## Execution ruling
The founder explicitly instructed “全部继续推进”; routine implementation choices remain developer decisions, not additional founder approvals. Do not stop at a plan.
