# Task 22 — Executable weak-scaling numerical benchmark

Uses **Python multiprocessing**, one CPU-bound process per worker (no GIL contention inside each worker). Each worker performs the same `k` midpoint integration iterations of `sin(x)+x²` with distinct deterministic offsets. Total work is `P×k`, while *local* work is constant. Processes are started and warmed up before wall-time measurements. Each configuration is repeated at least five times.

From the repository root:

```bash
python3 benchmarks/weak_scale_bench/benchmark.py --workers all --k 1200000 --runs 5
python3 benchmarks/fit_gustafson.py
python3 benchmarks/plot_comparison.py
```

`--workers all` visits every integer from 1 through detected logical hardware concurrency. For quick checks, `--workers 1,2,3,4,5` (only where supported), or `--workers powers` (powers of two plus the detected max). Results are **platform-specific**. Re-run the suite on the submission computer to replace included demonstration measurements, which were taken on another host. The argument `--k` must stay fixed across worker counts.

Speedup uses `S_observed(P)=P·mean(T_1)/mean(T_P)`, assuming equivalent per-worker CPU work. This extrapolates the uniprocessor runtime of `P` chunks; it is not a separately timed single-process run with `P×k` tasks. The reported fits are descriptive, not proof of a constant intrinsic α. CPU quota/oversubscription and OS scheduling may cause negative fitted α or large deviations. The benchmark records a checksum to discourage dead-code elimination or omitted work.
