# Task 11 — Sun–Ni Memory-Bounded Speedup Versus Gustafson

Sun and Ni identify three families of scaling constraints: (i) fixed size, (ii) fixed time, and (iii) fixed available memory. In memory-bounded scaling, problem dimension is selected to exploit expanded total memory rather than preselected directly from a time limit.

## A transparent simplified model
Let the baseline single-processor workload comprise non-scalable work fraction `s` and scalable fraction `1-s`. Let the scalable work increase by factor `g(P)=W_parallel(P)/W_parallel(1)` as memory increases, assuming comparable per-operation compute rate and no new communication. The serial execution time of the scaled problem is `s+(1-s)g(P)` (baseline normalized to 1); its P-processor time is `s+(1-s)g(P)/P`.

`S_memory(P;g) = [s+(1-s)g(P)]/[s+(1-s)g(P)/P]`.

- If `g(P)=1`, the formula specializes to **Amdahl**.
- If `g(P)=P`, the denominator is 1, yielding **Gustafson** `s+(1-s)P` in this particular normalization.
- Memory-limited growth is dictated by `M(P)` and the computation-to-memory function; for memory-proportional computational work, `g(P)≈P`. For a dense matrix with `M∝N²` and arithmetic `W∝N³`, choosing `N∝√P` gives `g(P)≈P^{3/2}` (subject to communication and replication costs).

## When does the Gustafson estimate miss reality?
**Overestimate:** if memory bandwidth saturates; replicated arrays shrink usable capacity; node-to-node traffic or load imbalance rises; algorithm cannot increase useful work enough; or its serial fraction grows. In these cases compute time can exceed the fixed-time assumption.

**Underestimate of achievable useful throughput for a different workload family:** if memory capacity enables a superlinear increase in *computational work* relative to data volume (e.g., `N³` arithmetic using `N²` storage), a memory-bounded job may process more work than Gustafson's `g(P)=P` example, but its runtime need not remain constant. These are different resource constraints and therefore not apples-to-apples speedups for an identical input.

**Reference:** X.-H. Sun & L. M. Ni, “Scalable Problems and Memory-Bounded Speedup,” *Journal of Parallel and Distributed Computing*, 19(1), 27–37 (1993), DOI `10.1006/jpdc.1993.1087`: https://www.sciencedirect.com/science/article/pii/S0743731583710877. The full original framework includes unequal workload allocation and communication; the expression above is a stated simplified reconstruction, not a claimed quotation of the full paper.
