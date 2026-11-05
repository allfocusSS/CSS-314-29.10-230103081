# Task 05 — Historical nCUBE/ten Case Reconstruction (1988)

## Evidence and historical setting
Gustafson, Montry and Benner reported three full-scale scientific applications (wave mechanics, fluid dynamics, structural analysis) on a **1024-processor MIMD hypercube**. Their primary research article reports a *fixed-size* speedup range of **502–637×** and a *scaled-problem* speedup range of **1009–1020×** when the work per processor is held fixed. These are **two measurements with distinct definitions**, not competing predictions for an identical input.

- Primary article: Gustafson, Montry & Benner, “Development of Parallel Methods for a 1024-Processor Hypercube,” *SIAM J. Scientific and Statistical Computing*, DOI `10.1137/0909041`: https://epubs.siam.org/doi/abs/10.1137/0909041
- Gustafson, “Reevaluating Amdahl's Law,” *Communications of the ACM* 31(5), pp. 532–533 (1988): https://web2.qatar.cmu.edu/~msakr/15346-s13/resources/GB/Reevaluating%20Amdahl%27s%20law%20-gustafson.pdf
- Related 1988 architectural discussion by Gustafson and Montry: https://bitsavers.trailing-edge.com/pdf/floatingPointSystems/T_Series/Gustafson_-_Programming_and_Performance_on_a_Cube-Connected_Architecture_1988.pdf

## Reconstruction
When a large problem is decomposed across 1024 nodes, each node can keep meaningful local computations while the **total** mesh, wavefront, or structural problem expands. Normalize a large parallel run: assume 0.4% of *parallel-run wall time* is serial. Gustafson predicts

`S_G(1024) = 1024 - 0.004(1023) = 1019.908×`.

By contrast, applying Amdahl's law to a fixed-size problem with a **uniprocessor** serial fraction `s_A=0.004` gives

`S_A(1024)=1/[0.004+0.996/1024]≈201.1×`, with limit `250×`.

The common but invalid inference is that `s_A` and `α` represent the same measured fraction for the same problem. In the experiments, changing problem size changes the single-processor baseline and effective serial-to-parallel-work ratio. Scientific applications can reasonably demand greater spatial resolution or a larger physical domain when more processors are available.

## Experimental methodology and caveats
The study emphasized spatial decomposition, reducing global serial work and communication overhead, and choosing algorithms matched to the hypercube. Published ranges are historical *observations*; our `1019.908×` figure is an **idealized reconstruction**, not a fourth measured result. The classical equations do not show that extra work has zero cost, that runtime is perfectly constant, or that every application scales similarly. See Task 03 for reconciliation of serial-fraction definitions.
