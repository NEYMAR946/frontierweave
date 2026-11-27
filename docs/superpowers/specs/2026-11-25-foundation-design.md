# FrontierWeave foundation design
Founder: RPF. Working English name: FrontierWeave (frontier + weave). Naming search found no exact match in the bounded results; this is not trademark clearance.
The source asks for an independent, evolving open-world technology initiative, not a single-game mod. The founder's latest direct correction is binding: “这是属于人类精神世界和现实世界的一个关键事业。” Say 关键事业, not merely 工程.
## Approach and decisions
Choose an engine-neutral Python 3.11+ reference core, SQLite storage and original browser demo; export generated geometry to glTF 2.0 for adapters. This yields runnable evidence without a paid service or game assets. A Godot-first implementation would give faster 3D gameplay, but bind tests to an uninstalled engine. A custom engine would duplicate mature work. Godot is the first planned runtime adapter, not an implemented runtime.
Use metres, integer currency cents, stable seeds, versioned JSON and no model-generated executable code. AI planners may supply constrained intentions in a future provider; the first generator is a deterministic procedural baseline. No inference or GPU claims.
## Deliverables and interfaces
- Interiors: generate(building_id, seed, width=18, depth=14)->dict; validate geometry; dwell trigger observe(id, near, now_ms)->bool.
- Storage: LayoutStore(path).get_or_create(id, seed, width, depth)->dict; identical world revisits survive process restart; changed footprint rejects.
- Economy: Economy(path).execute(command_id, action, args)->dict; atomic SQLite transaction; duplicate same command replays; different payload with same id rejects.
- Phone: Phone(economy).dispatch(app_id, command_id, action, args)->dict; explicit business-app allowlist.
- Adapter: export_gltf(layout,path), original box geometry only.
- Demo: loopback-only HTTP, floorplan + phone, persisted economy, dwell trigger and glTF export.
Eight independent module contracts are documented; vehicles, narrative, compute scheduler and live engine adapters remain design-only.
## Scope and evidence
CPU: observed Ryzen 7 5800X; RAM: observed 64 GiB; GPU: observed RX580 2048SP. Requested RX6700XT12GB is a separate, unexecuted target profile.
No commercial game integration, production multiplayer, real-money economy, model download, external inference, outgoing invitations, or asset import.
Keep private conversation files, account observations and contact drafts outside the public project. Public docs include only the extracted manifesto, selected menus and safe derived statements.
The five selected site menus are preserved in order.
## Acceptance and review focus
Two independently runnable loops with real tests/logs: dwell->layout->save->reopen and phone->buy->produce->sell->reopen.
Review invalid dimensions/nonfinite values; cached footprint conflicts; insufficient resources and failed-command rollback; duplicate/concurrent commands; HTTP cross-origin and oversized body rejection.
Publication requires an exact clean-file manifest, fresh test result and verified destination. An absent repository-creation tool or unauthenticated browser leaves publication pending without blocking local work.
