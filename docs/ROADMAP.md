# Roadmap: evidence gates, not percentages
## Current focus — Founder clarification, 2026-11-28
Two core directions: **open more rooms/spaces** (including manholes, sheltered spaces and enclosed telephone booths), and **phone-led property ownership connected to generated interiors**, so players can inhabit their property and experience different lives.

First connected experience: **phone → find/unlock/buy property → open entrance → generated interior → save and revisit**. This is planned, not implemented by the existing workshop demo. See [full focus](FOCUS_20261128.md) / [中文](FOCUS_20261128.zh-CN.md).

Goods, orders, home delivery, professional management, mayorship/elections, vehicles, narrative and further ideas remain an **imagination horizon**, not current parallel delivery commitments.

## Existing technical evidence gates
The historical table below records candidate technical checks. It does not override the two current gameplay priorities or schedule every module at once.
| Gate | Observable result | Status at initial local implementation |
|---|---|---|
| R0 reference loops | repeatable dwell/layout/reopen and buy/produce/sell/reopen tests | local tests available |
| R1 runtime interior | import glTF in Godot, walk through doors, test collision and navigation | pending |
| R2 evaluated AI planning | constrained planner beats procedural baseline on declared criteria; recorded inference/cost/latency | pending |
| R3 living economy | multi-property supply chain, transport delay, shortages, worker costs and load tests | pending |
| R4 independent modules | typed mechanical sockets and narrative branch tests against stable contracts | pending |
| R5 resource budgets | cancellable jobs, VRAM limits, main-thread p95 impact under baseline | pending |
| R6 multiple runtimes | same fixture accepted by at least two real engines | pending |
| R7 release/community | clean published repo, CI result, reviewed first contributions, consented credits | initial repo and4 CI jobs passed; community contribution/credits still pending |
Ten-year mission is a direction, not a schedule guarantee. Each gate must state inputs, run command, observed evidence and limits; failed experiments stay in history.
