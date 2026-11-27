# AI compute and performance

Version: experimental/1

Input: Job(cost estimate, deadline, priority, cancellation token).

Output: Admission/complete/cancel/fallback receipt and measured timings.

Boundary: No device/backend assumptions; budget gate before allocation; main thread not blocked.

Status: Contract only; CPU layout benchmark available, GPU scheduler pending.

Acceptance: attach a runnable fixture, positive and negative result, resource costs, source provenance and failure/rollback observation. Contract changes go through an RFC; no hidden dependency on another module's implementation.
