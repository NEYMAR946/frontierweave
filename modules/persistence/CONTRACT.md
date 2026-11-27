# World-state persistence

Version: experimental/1

Input: Versioned snapshots/events with stable world/entity ids.

Output: Durable reopen, migration receipt and replay result.

Boundary: Storage adapters independent of rendering; production migrations require copy/rollback tests.

Status: SQLite layouts/economy/idempotency reference; distributed sync pending.

Acceptance: attach a runnable fixture, positive and negative result, resource costs, source provenance and failure/rollback observation. Contract changes go through an RFC; no hidden dependency on another module's implementation.
