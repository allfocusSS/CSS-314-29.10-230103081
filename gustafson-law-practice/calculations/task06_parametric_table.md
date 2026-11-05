# Task 06 — Parametric Speedup Across Processor Densities

**Given:** Parallel-machine serial fraction `α=0.04`. By Gustafson,

`S_G(P)=P-α(P-1)=0.96P+0.04` and `E(P)=S(P)/P=0.96+0.04/P`.

| P (processors) | Substitution and scaled speedup S(P) | Efficiency E(P) | Efficiency (%) |
|---:|---:|---:|---:|
| 16 | 16 − 0.04×15 = 15.40 | 0.96250000 | 96.250000% |
| 64 | 64 − 0.04×63 = 61.48 | 0.96062500 | 96.062500% |
| 256 | 256 − 0.04×255 = 245.80 | 0.96015625 | 96.015625% |
| 1,024 | 1024 − 0.04×1023 = 983.08 | 0.96003906 | 96.003906% |
| 4,096 | 4096 − 0.04×4095 = 3,932.20 | 0.96000977 | 96.000977% |
| 16,384 | 16384 − 0.04×16383 = 15,728.68 | 0.96000244 | 96.000244% |

**Conclusion:** Efficiency decreases monotonically because `E'(P)=-0.04/P²<0` for continuous `P>0`, and tends to `96%` as `P→∞`. Despite increasing P by 1024× from 16 to 16,384, efficiency decreases by only about `0.249756` percentage points. Under a *constant* `α=4%` weak-scaling model, absolute scaled speedup continues increasing almost linearly. Any real growth of `α(P)` due to communication can invalidate this optimistic trend.
