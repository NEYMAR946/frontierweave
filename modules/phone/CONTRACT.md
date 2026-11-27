# In-world phone applications

Version: experimental/1

Input: Registered app manifest, allowlisted command envelope.

Output: View model and command results.

Boundary: No arbitrary script execution or direct DB writes by apps.

Status: Business app dispatch and loopback demo implemented; plugin sandbox pending.

Acceptance: attach a runnable fixture, positive and negative result, resource costs, source provenance and failure/rollback observation. Contract changes go through an RFC; no hidden dependency on another module's implementation.
