# Task 19 — Monte Carlo as Near-Ideal Weak Scaling

For `P` workers, keep `k` independent samples per worker; total independent useful work `W(P)=Pk`. With per-sample cost `c`, useful compute time per worker is `t_c=ck` (constant). Sources of nonzero overhead include master initialization, stream/seed assignment (must avoid overlaps), aggregating partial sums, serialization of results, random-number generator initialization/state, logging, and input/output.

Assume fixed `t_s` of truly serial work and a reduction tree with `⌈log₂P⌉` levels and nonoverlapped per-level latency `τ`. Then

`T_P=t_s+t_c+τ⌈log₂P⌉`.

For the same **scaled workload**, a simplified single-processor execution time is `T_1(P)=t_s+P t_c` (a single processor accumulates samples locally, and does not incur a distributed reduction). Thus:

**`S_measured-model(P)=[t_s+Pt_c]/[t_s+t_c+τ⌈log₂P⌉]`**.

This is a more precise model than counting distributed reduction as identical single-processor serial work. A tree reduction exchanges only `O(log P)` messages per processor rather than the `Θ(P)` serialization of a naive centralized collection. If `t_c≫τ log₂ P`, the overhead is negligible and throughput almost scales linearly; if `k` is small, reduction and process startup destroy scaling.

## Example (hypothetical, not a measurement)
Set `t_s=2 ms`, `t_c=100 ms`, `τ=0.4 ms`, `P=1024`, so `τ log₂ P=4 ms`, `T_P=106 ms`, `T_1(P)=102,402 ms` and model scaled speedup is approximately `966.06×`. The observed non-compute share on the parallel machine is `(2+4)/106≈5.66%`; it is not equivalent to a fixed-size one-processor serial fraction. As P grows without increasing local k, `log P` may eventually undermine fixed-time behavior.

**Correct PRNG usage:** independent reproducible streams or counter-based generation avoid duplicate sample sequences without making sampling itself serial. Thread-safe accumulation and reduction topology should be benchmarked explicitly.
