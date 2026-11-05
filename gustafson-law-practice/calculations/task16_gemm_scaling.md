# Task 16 — Dense Matrix Multiplication (GEMM) Weak Scaling

For square dense matrix multiplication, useful arithmetic work is `W(N)≈c N³` and input/output matrix storage is `M(N)=Θ(N²)`.

For constant ideal **parallel compute time** with P identical processors and balanced operations,

`T_compute(P)≈cN(P)³/P = cN_1³`, so `N(P)³=P N_1³` and **`N(P)=N_1 P^(1/3)`**.

Example starting at `N_1=1000` (displayed targets rounded to a whole row/column count):

| P | N / N₁ | Illustrative target N | Distributed per-core matrix storage ratio vs P=1: `N²/P` |
|---:|---:|---:|---:|
| 1 | 1.0000 | 1,000 | 1.000000 |
| 8 | 2.0000 | 2,000 | 0.500000 |
| 64 | 4.0000 | 4,000 | 0.250000 |
| 512 | 8.0000 | 8,000 | 0.125000 |
| 4,096 | 16.0000 | 16,000 | 0.062500 |

Total matrix memory grows `N(P)²∝P^(2/3)`; if ideally distributed, per-core memory scales `P^(-1/3)` for three matrices. If memory *rather than compute time* is the constraint, `N∝P^(1/2)` can fit increasingly large distributed matrices, but total arithmetic becomes `P^(3/2)` and ideal compute time increases `P^(1/2)`, breaking constant-time weak scaling.

**Caveat:** Data replication, communication-avoiding algorithms, reductions, network bandwidth, and initial/terminal transfers change real matrix-multiplication scaling. This derivation isolates arithmetic and memory asymptotics.
