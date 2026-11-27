# Narrative and parallel worlds

Version: experimental/1

Input: Consented player/world facts, validated event proposals, branch id.

Output: Reversible branch events with seed/model metadata.

Boundary: No planner can directly change canonical world or execute code; privacy/opt-out required.

Status: Contract only; next test: branch event cannot mutate sibling world.

Acceptance: attach a runnable fixture, positive and negative result, resource costs, source provenance and failure/rollback observation. Contract changes go through an RFC; no hidden dependency on another module's implementation.
