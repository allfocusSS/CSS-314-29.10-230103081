# Task 23 — Empirical Data Collection and Regression Fit

**Provenance:** Actual deterministic Python multiprocessing measurements on a Linux execution host, **not** on the student's Mac. Data are in [`benchmarks/results.csv`](../benchmarks/results.csv) (25 raw measurements, 5 runs for each of 5 processor counts) and [`benchmarks/summary.csv`](../benchmarks/summary.csv) (sample means, standard deviations and standard errors). Hardware details are saved in [`benchmarks/hardware.json`](../benchmarks/hardware.json). `k=1,200,000` CPU integration iterations per worker is fixed; total work is `P×k`. Workers are prewarmed with one untimed run.

| Workers P | Mean wall time (s) | Sample std dev (s) | Scaled speedup | ±1 SEM speedup |
|---:|---:|---:|---:|---:|
| 1 | 0.137046 | 0.003779 | 1.0000 | ±0.0000 |
| 2 | 0.138238 | 0.007172 | 1.9828 | ±0.0521 |
| 3 | 0.169315 | 0.008600 | 2.4282 | ±0.0628 |
| 4 | 0.246949 | 0.001514 | 2.2198 | ±0.0280 |
| 5 | 0.296884 | 0.013654 | 2.3081 | ±0.0553 |

## Definitions and least-squares fit
For each worker count, `μ_P` is the mean of five independently timed workloads and `σ_P` is their **sample** standard deviation (`n−1` normalization). With fixed work `k` per worker, we estimate the serial time for `Pk` samples as `P×μ_1`. Thus **`S_obs(P)=P μ_1/μ_P`**; this is a throughput-based scaled speedup proxy and assumes single-worker work per sample has similar cost.

Fit a one-parameter Gustafson model `S_model(P)=P−α(P−1)` using *unweighted* ordinary least squares with the `P=1` intercept fixed at one:

`min_α Σ_i [S_obs(P_i)−P_i+α(P_i−1)]²`.

Differentiate with respect to α and set to zero:

**`α_fit=[Σ_i (P_i−1)(P_i−S_obs(P_i))] / [Σ_i (P_i−1)²]`**.

Fitted result: **`α_fit=0.57563137`** (about `57.56%`) with speedup-unit RMSE **`0.400525`**.

`P=1` contributes zero to this fit, but establishes the baseline. Standard error of the speedup is estimated by first-order error propagation `SEM(S_P)≈S_P·sqrt[(SEM(μ_1)/μ_1)²+(SEM(μ_P)/μ_P)²]` for `P>1`. Error bars share the `μ_1` baseline and therefore **are correlated**; this illustrative fit does not pretend to be an exact independent weighted inference. The baseline speedup is 1 by definition and its error bar is shown as zero.

## Interpretation
This large fitted α is a descriptive compromise across five *nonlinear* points, **not** evidence that the application intrinsically has a 57.56% serial code path. CPU quota, scheduling, memory bandwidth, and contention affect observed timings. Fit residuals and a possible change in α with P mean the constant-α Gustafson assumptions are not fully met. `benchmarks/fit_gustafson.py` and the raw CSV permit an independent audit. Re-run on the submission computer for its own empirical evidence.
