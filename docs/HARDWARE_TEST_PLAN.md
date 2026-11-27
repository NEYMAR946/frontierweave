# Hardware acceptance plan
## Separate profiles
Requested target: Ryzen 7 5800X, RX6700XT12GB, 64GB RAM.
Observed execution host on 2026-11-25: Ryzen 7 5800X, AMD RX580 2048SP, 64GB RAM; a virtual display adapter is also present. No hardware identifiers are stored.
A target GPU result cannot be inferred from a CPU run or another GPU.

## Repeatable stages
1. CPU-only reference: Python version, OS, seed set 0..199, footprint18x14m, output schema and p50/p95/max generation time. Run `python run.py bench --out evidence/local/bench-new.json`. Record three independent runs before comparing performance.
2. Persistence/economy: fresh DB, deterministic scenario, close/reopen, duplicate/concurrent commands, shortage rollback. Include full suite log.
3. Godot baseline on actual target hardware: record engine/driver version and rendering backend, resolution1920x1080, fixed camera/path/scene, VSync setting and warmup60s + capture120s. Measure main-thread and GPU frame time p50/p95/p99, RAM and dedicated VRAM. Repeat3x.
4. Enable generation under the same scene, then optional model planning as a separate condition. Record queue/cancellation events, frame-time difference, inference time, model/version/quantization, invalid-plan rate and quality rubric.
5. Candidate budgets, not achieved results: incremental main-thread p95 under2ms; extra peak VRAM under6GiB on12GiB target; reject oversize work before allocation; cancel on leaving; preserve a deterministic fallback. Revise budgets from measurements, not optimism.

Do not assume CUDA on AMD. Evaluate Vulkan/DirectML/ROCm only after checking the exact OS, device and runtime support matrix. No driver update, stress test, inference model, GPU benchmark or power configuration change was performed.
Success requires the actual target machine plus logs. Thermal throttling, crash or missing telemetry makes that observation inconclusive; do not alter clocks or security settings to force a pass.

## Availability update — 2026-11-25
The founder reports that the RX6700XT is currently under repair. This explains its absence from the current execution host; it is a user-reported availability fact, not an independent repair diagnosis. Return date and post-repair condition are unknown. Continue CPU/reference logic, persistence and UI work on the current host; defer target-GPU performance and inference acceptance until the card returns. Do not repeat hardware mismatch diagnosis or substitute RX580 results for6700XT results.
