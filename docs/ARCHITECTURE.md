# Architecture
```text
versioned intents / commands
  ├── interiors → layout → LayoutStore(SQLite) → glTF / future engine adapter
  └── phone registry → economy transaction → world state + command receipt(SQLite)
local browser ← loopback HTTP ← reference systems
```
Data units: metres; Y up for export; integer cents; explicit command IDs; deterministic seed and generator version. Production frame timing, model inference and simulation time are separate clocks.
The reference economy changes time only on a bounded produce command; offline accrual is not implemented.
One SQLite database can contain independent layout and economy tables. Each command transaction atomically stores both new state and its replay receipt. A conflicting command-id payload rejects.
Interfaces are prototypes, not stable SDK promises. A new major schema requires migration tests and a rollback/copy strategy; cached spec conflicts currently reject rather than silently regenerate.
Keep visuals/runtime independent of simulation. Runtime adapters map neutral scenes to engine nodes, collision and navigation. Exporting a file is not evidence that those runtime features work.
