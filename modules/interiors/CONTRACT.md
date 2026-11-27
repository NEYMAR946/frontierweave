# AI-assisted interiors

Version: experimental/1

Input: BuildingSpec(id, footprint_m, use, seed, generator_version).

Output: LayoutV1(rooms, door graph, furniture placements, provenance).

Boundary: No economy, phone or engine imports; optional planners return constrained intents only.

Status: Procedural reference implemented; AI provider and runtime navigation pending.

Acceptance: attach a runnable fixture, positive and negative result, resource costs, source provenance and failure/rollback observation. Contract changes go through an RFC; no hidden dependency on another module's implementation.
