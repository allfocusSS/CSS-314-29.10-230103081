# Task 01 — Strong Scaling vs. Weak Scaling

## Definitions and assumptions
Let `P` be the number of processors; `W(P)` the number of useful operations; `T(P,W)` the runtime. In an idealized computation with a serial stage `a` and fully parallel work `b(W)`, `T(P,W) = a + b(W)/P`. The two classical laws answer **different questions**, not contradictory predictions of the same experiment.

| Feature | Amdahl (1967): strong/fixed-size | Gustafson (1988): weak/fixed-time |
|---|---|---|
| Problem size | `W(P) = W_0`, independent of `P` | Parallelizable work grows with `P`, ideally `W_parallel(P) = Θ(P)` |
| What is held fixed? | Problem data and total operations | Parallel-machine wall-clock time |
| What changes? | Time should decrease | Problem resolution, samples, or spatial domain increase |
| Serial fraction | `s_A` measured on single processor for the **fixed** workload | `α` measured as fraction of total runtime on the **parallel** machine for the scaled workload |
| Speedup | `S_A(P)=1/[s_A+(1-s_A)/P]` | `S_G(P)=P-α(P-1)` |

For `0<s_A≤1`, `lim_{P→∞} S_A(P)=1/s_A`. Under Gustafson, if the parallel run's `α` stays bounded away from 1, `S_G(P)=Θ(P)`. This is an extrapolation of *useful work processed in approximately the same time*, not a promise that any fixed job runs arbitrarily fast.

## How dimension changes as `P→∞`
Amdahl: the total computational problem and its dimension `N` stay constant (`N(P)=N_0`). Gustafson: the problem expands to occupy added processors. The dimensional scaling depends on the algorithm: for `W(N)=Θ(N^d)`, ideal `W(P)=Θ(P)` gives `N(P)=Θ(P^{1/d})`. For example, a 3D grid with `W∝N³` has linear dimension `N∝P^{1/3}`, **not** `N∝P`.

## Interpretation and limitations
Gustafson's model is useful when increasing resolution or total data has scientific value and memory permits. Amdahl's model is useful for latency and fixed requests. Both ignore or idealize synchronization, bandwidth, load imbalance, and changing algorithmic complexity. If serial time and communication grow with `P`, `α` need not remain constant; real efficiency can fall.

**References:** Amdahl (1967); Gustafson, *Reevaluating Amdahl's Law*, Communications of the ACM 31(5), 1988; assignment sheet pp. 1–2.
