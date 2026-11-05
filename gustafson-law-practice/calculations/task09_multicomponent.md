# Task 09 — Multi-Component Workload Partitioning

Parallel wall-clock fractions: phase A disk I/O and broadcast = 2% = 0.02; phase B boundary synchronization = 6% = 0.06; phase C flux/domain computation = 92% = 0.92. For this task, assume **A and B are entirely nonparallelizable** and that phase C is ideally divisible and scaleable.

Aggregate serial fraction: `α=A+B=0.02+0.06=0.08`. Parallel fraction `p=0.92`; total `α+p=1`.

Using `S_G(P)=α+pP`:

| Processors P | Calculation | Scaled speedup S_G | Efficiency S_G/P |
|---:|---|---:|---:|
| 512 | `0.08 + 0.92×512` | **471.12×** | 0.92015625 (92.015625%) |
| 2048 | `0.08 + 0.92×2048` | **1884.24×** | 0.9200390625 (92.00390625%) |

**Sensitivity:** Boundary exchanges are usually parallel communications rather than literally serial operations, and disk I/O may overlap with compute. Treating the complete 6% as serial is a conservative simplifying assumption requested by this phase classification. For actual weak scaling, phase percentages should be measured again at each P; they are not guaranteed constant.
