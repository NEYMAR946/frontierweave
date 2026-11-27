# Modular vehicles and machinery

Version: experimental/1

Input: PartCatalog with typed sockets, dimensions, mass and allowed constraints.

Output: Validated AssemblyGraph and immutable modification events.

Boundary: No graphics or economy dependency; never import real vehicle assets without rights.

Status: Contract only; next test: incompatible socket rejects without changing assembly.

Acceptance: attach a runnable fixture, positive and negative result, resource costs, source provenance and failure/rollback observation. Contract changes go through an RFC; no hidden dependency on another module's implementation.
