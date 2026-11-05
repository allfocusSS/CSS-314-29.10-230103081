# Gustafson's Law & Weak Scaling — Complete Practice Repository

**Course:** Parallel & Distributed Computing Architecture  
**Source:** Sufyan bin Uzayr, *Practice Task Sheet: Gustafson's Law & Weak Scaling*, 6 pages, 25 tasks (ungraded comprehensive practice).  
**Status:** Tasks **01–25** solved, documented, and supplied with runnable code. The included empirical benchmark was genuinely executed on a **Linux container/VM test host**, not a student's personal Mac. Regenerate measurements on the submission machine before claiming host-specific performance.

## Table of contents
1. [Core scaling formulas](#core-scaling-formulas)
2. [Practical design guidance](#practical-design-guidance)
3. [Full task index](#full-task-index)
4. [Installation and execution](#installation-and-execution)
5. [Measurement validity and hardware provenance](#measurement-validity-and-hardware-provenance)
6. [References](#references)
7. [Git repository submission](#git-repository-submission)

## Core scaling formulas

| Model / metric | Expression | Meaning |
|---|---|---|
| Amdahl's law | `S_A(P)=1/[s_A+(1-s_A)/P]` | Fixed work; `s_A` on one-processor baseline |
| Gustafson's law | `S_G(P)=P−α(P−1)=α+(1−α)P` | Scaled work; `α` observed on P-processor run |
| Gustafson efficiency | `E_G(P)=S_G/P=1−α+α/P` | Constant-α weak scaling |
| Gustafson asymptote | `lim_(P→∞)E_G(P)=1−α` | **Only if α remains constant** |
| Fixed-size Amdahl ceiling | `lim_(P→∞)S_A(P)=1/s_A`, `s_A>0` | Finite maximum speedup for fixed input |
| Empirical weak-scaling proxy | `S_obs(P)=P·T̄(1)/T̄(P)` | Equal **local** work k; scaled total work Pk |
| Relative weak-scaling timing | `T_P=s+p+C(P)` | Communication can violate fixed-time premises |
| Ideal work scaling | `W(P)=Θ(P)` | Constant total work per processor |

The crucial distinction is that `s_A` and `α` use **different workloads and reference machines**. Substituting the same number in both curves is a thought experiment, not proof that the formulas disagree on identical measured workloads.

## Practical design guidance

Choose Gustafson-style design when increasing domain size, resolution, Monte Carlo sample count, or throughput is scientifically useful; tasks can be distributed in approximately equal-size chunks; individual nodes have enough working memory; and communication remains bounded relative to local useful compute. For latency-sensitive requests of a fixed size, use Amdahl analysis. For memory-limited problems, apply Sun–Ni-style constraints; for latency/bandwidth-limited workloads (BFS, large FFT transposes), model overhead and check isoefficiency rather than relying on the ideal formula.

Engineering checklist: define the sequential baseline; document what grows with P; measure α **after** scaling the input; gather at least five timed repeats; check processor binding/oversubscription; record cache, NUMA, frequency, throttling, data distribution, and peak memory where independently observable; separate fitted models from actual measurements. A least-squares α is a *descriptive fit* and not necessarily an invariant code property.

## Full task index

| Task | Deliverable / topic | Relative path |
|---|---|---|
| 01 | [Fixed-size vs fixed-time](theory/task01_scaling_models.md) | `theory/task01_scaling_models.md` |
| 02 | [Derive scaled speedup](theory/task02_derivation.md) | `theory/task02_derivation.md` |
| 03 | [Serial-fraction frames](theory/task03_serial_invariance.md) | `theory/task03_serial_invariance.md` |
| 04 | [Asymptotic efficiency](theory/task04_asymptotic_limits.md) | `theory/task04_asymptotic_limits.md` |
| 05 | [1024-node nCUBE case](theory/task05_historical_ncube.md) | `theory/task05_historical_ncube.md` |
| 06 | [Parametric table](calculations/task06_parametric_table.md) | `calculations/task06_parametric_table.md` |
| 07 | [Maximum α](calculations/task07_tolerable_serial.md) | `calculations/task07_tolerable_serial.md` |
| 08 | [Amdahl vs Gustafson](calculations/task08_cross_divergence.md) | `calculations/task08_cross_divergence.md` |
| 09 | [Three phases](calculations/task09_multicomponent.md) | `calculations/task09_multicomponent.md` |
| 10 | [3D memory bounds](calculations/task10_memory_growth.md) | `calculations/task10_memory_growth.md` |
| 11 | [Sun–Ni model](theory/task11_sun_ni_comparison.md) | `theory/task11_sun_ni_comparison.md` |
| 12 | [Communication overhead](theory/task12_communication_penalty.md) | `theory/task12_communication_penalty.md` |
| 13 | [Failure cases](theory/task13_failure_cases.md) | `theory/task13_failure_cases.md` |
| 14 | [Isoefficiency](theory/task14_isoefficiency.md) | `theory/task14_isoefficiency.md` |
| 15 | [Energy model](theory/task15_energy_scaling.md) | `theory/task15_energy_scaling.md` |
| 16 | [GEMM scaling](calculations/task16_gemm_scaling.md) | `calculations/task16_gemm_scaling.md` |
| 17 | [3D stencil scaling](calculations/task17_stencil_scaling.md) | `calculations/task17_stencil_scaling.md` |
| 18 | [N-body methods](analysis/task18_nbody_scaling.md) | `analysis/task18_nbody_scaling.md` |
| 19 | [Monte Carlo](analysis/task19_monte_carlo.md) | `analysis/task19_monte_carlo.md` |
| 20 | [Graph traversal](analysis/task20_graph_processing.md) | `analysis/task20_graph_processing.md` |
| 21 | [Model simulator + CSV + chart](benchmarks/simulator.py) | `benchmarks/simulator.py` |
| 22 | [Multi-process benchmark](benchmarks/weak_scale_bench/benchmark.py) | `benchmarks/weak_scale_bench/benchmark.py` |
| 23 | [Raw data and regression](analysis/task23_regression_report.md) | `analysis/task23_regression_report.md` |
| 24 | [Figure + hardware audit](analysis/task24_hardware_audit.md) | `analysis/task24_hardware_audit.md` |
| 25 | [Master guide](README.md) | `README.md` |

Additional linked artifacts: [`benchmarks/simulator_results.csv`](benchmarks/simulator_results.csv) (Task 21), [`benchmarks/plots/task21_models.png`](benchmarks/plots/task21_models.png) (Task 21), [`benchmarks/results.csv`](benchmarks/results.csv) (Task 23, 25 raw trials), [`benchmarks/summary.csv`](benchmarks/summary.csv), [`benchmarks/fit_results.json`](benchmarks/fit_results.json), [`benchmarks/hardware.json`](benchmarks/hardware.json), [`plots/scaling_comparison.png`](plots/scaling_comparison.png) and [`plots/scaling_comparison.pdf`](plots/scaling_comparison.pdf) (Task 24), [`tests/test_scaling.py`](tests/test_scaling.py), and [`benchmarks/weak_scale_bench/README.md`](benchmarks/weak_scale_bench/README.md).

## Installation and execution

Run from repository root, using Python **3.10+**. On macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt

# Task 21: ideal model CSV and plot for 1 to 65,536 processors
python3 benchmarks/simulator.py --cores powers --fractions 0.001,0.01,0.04,0.08,0.20

# Task 22: actual weak-scaling benchmark, P from 1 to detected logical concurrency
python3 benchmarks/weak_scale_bench/benchmark.py --workers all --k 1200000 --runs 5

# Task 23: summary and least-squares regression
python3 benchmarks/fit_gustafson.py

# Task 24: 300-dpi PNG plus vector PDF
python3 benchmarks/plot_comparison.py

# Tests of formulas, fitting, CLI inputs, and workload invariants
python3 -m unittest discover -s tests -v
```

Matplotlib is required only for charts. Model equations, the benchmark, and least-squares fitting use Python's standard library. For shorter tests, set worker counts explicitly, e.g. `--workers 1,2,3,4,5` **only if the machine exposes at least five logical CPUs**. A multi-core benchmark may show poor scaling if a container has a CPU quota smaller than the exposed count.

## Measurement validity and hardware provenance

This package's run was performed on **Linux-6.18.57-x86_64-with-glibc2.41** at UTC time **2026-11-05T09:48:03.465163+00:00**, with **5 logical CPUs exposed** and CPU quota **`400000 100000`**. Five worker configurations (P=1..5) each have five measured runs; the regression fits **`α≈0.575631`**. The data show major degradation beyond P=2, and no physical memory channel count or thermal/NUMA telemetry was available. See [Task 23](analysis/task23_regression_report.md) and [Task 24](analysis/task24_hardware_audit.md). Do **not** describe these as runs performed on the submitter's computer. Re-running the four commands above regenerates all empirical files for the local host.

## References

1. G. M. Amdahl, “Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities,” AFIPS Spring Joint Computer Conference, 1967.
2. J. L. Gustafson, “Reevaluating Amdahl's Law,” *Communications of the ACM*, vol. 31, no. 5, pp. 532–533, May 1988. [Archive PDF](https://web2.qatar.cmu.edu/~msakr/15346-s13/resources/GB/Reevaluating%20Amdahl%27s%20law%20-gustafson.pdf).
3. J. L. Gustafson, G. R. Montry, R. E. Benner, “Development of Parallel Methods for a 1024-Processor Hypercube,” *SIAM Journal on Scientific and Statistical Computing*, DOI [10.1137/0909041](https://epubs.siam.org/doi/abs/10.1137/0909041).
4. X.-H. Sun and L. M. Ni, “Scalable Problems and Memory-Bounded Speedup,” *Journal of Parallel and Distributed Computing* 19(1):27–37 (1993), DOI [10.1006/jpdc.1993.1087](https://www.sciencedirect.com/science/article/pii/S0743731583710877).
5. Assignment PDF, *Practice Task Sheet: Gustafson's Law & Weak Scaling*, pp. 1–6; the submitted task statement is used for scope and filenames.

## Git repository submission

The assignment requests a **personal Git repository** with a folder or branch `gustafson-law-practice/` and logical subdirectories. This download is that ready-to-commit folder. It is **not** claimed to have been pushed to any remote repository. Put the folder inside your designated repository and commit task groups (for example `feat: complete tasks 01-05 theory`, `feat: add tasks 21-24 benchmark and empirical analysis`, `docs: add task 25 master guide`). Update Task 24's hardware report if re-running on a different machine.
