# Task 24 — Hardware Audit and Empirical vs. Theoretical Curves

## Deliverables
- Publication-resolution PNG: [`plots/scaling_comparison.png`](../plots/scaling_comparison.png) (300 dpi).
- Vector PDF: [`plots/scaling_comparison.pdf`](../plots/scaling_comparison.pdf).
- Reproducible plotting script: [`benchmarks/plot_comparison.py`](../benchmarks/plot_comparison.py).
- Hardware observation: [`benchmarks/hardware.json`](../benchmarks/hardware.json).

Each plot shows four curves: ideal `S=P`; Gustafson `S=P−α_fit(P−1)`; measured scaled speedup with `±1 SEM` error bars across five runs; and an **illustrative**, not identically calibrated, Amdahl curve `1/[α_fit+(1−α_fit)/P]`. Amdahl's serial fraction belongs to a single-processor fixed-workload baseline; using the same numeric α is a graphical convention only.

## Environment and hardware (captured, not inferred)

| Feature | This benchmark host |
|---|---|
| Environment | Linux container/VM environment; **not** the user's Mac |
| OS | Linux-6.18.57-x86_64-with-glibc2.41 |
| CPU identifier | INTEL(R) XEON(R) PLATINUM 8573C (virtualized/host-reported) |
| Logical CPUs exposed | 5 (affinity: 5) |
| CPU scheduling quota | `400000 100000` CPU microseconds per period; implies **4 CPU-equivalents** when CPU period is 100,000 μs |
| CPU cache reported by sysfs | L1 Data 48K; L1 Instruction 32K; L2 Unified 2048K; L3 Unified 266240K |
| DRAM memory channel count | **Not verified; unavailable in this environment** |
| Physical NUMA boundaries | **Not measured; unavailable from experiment** |
| Timing backend | ProcessPoolExecutor (multiprocessing) |
| Per-worker operations | 1,200,000 |
| Trials | 5 measured, 1 warmup per P |

A reported model name, cache sizes, and visible CPU count from a virtualized environment are not a verified inventory of the user's physical computer or its memory channels. The container's CPU quota is relevant even if five logical CPUs are exposed.

## Observed pattern
Measured S is about **1.983× at P=2** and **2.308× at P=5**, versus ideal 2× and 5×. Runtime increases substantially at P=4–5 while the per-worker problem size stays fixed. At five workers, competing for an approximately four-core CPU quota can contribute to oversubscription; scheduling/cgroup restrictions make ideal weak scaling unrealistic. These effects are **consistent with** the observed slowdown, but causal attribution requires additional instrumentation.

Other possible factors to investigate: CPU frequency changes and thermal throttling, cache and memory bandwidth saturation, remote NUMA access on multisocket machines, Python process scheduling, and the worker-task dispatch layer. **No core-frequency/thermal sensor traces, memory-channel measurements, or NUMA locality traces were collected**, so neither throttling nor NUMA effects are proven causes here. On a physical host, inspect its topology/frequency sensors and repeat under stable power/thermal conditions with process affinity and enough workload per worker.

## Reproducibility and limits
The empirical sample is only five worker counts, each with five independent measurements. Results are current-environment exemplars, not transferable performance guarantees. Use `python3 benchmarks/weak_scale_bench/benchmark.py --workers all` on the actual machine, then refit and replot. Preserve raw CSV and audit JSON. Amdahl/Gustafson model overlays compare definitions, not identical workloads.
