# Task 13 — Algorithms Where Weak Scaling Can Fail

## Failure A: 3D distributed FFT with global transposes
A 3D FFT can distribute `N³` grid values, keeping `N³/P=k` constant. Computation per worker is roughly `Θ(k log N)`, which **increases** slowly because `N∝P^{1/3}`. More importantly, pencil/slab decompositions often require one or more all-to-all transposes. Depending on topology and collective algorithm, the number of messages, network bisection demand, and latency rise with processor count. A stylized runtime is `T_P≈a k log N + β bytes(P)+λ messages(P)`. Even though local *data size* remains fixed, `T_P` need not stay fixed. At high `P`, synchronization and network contention dominate.

## Failure B: parallel BFS on a skewed/power-law graph
In level-synchronous BFS, each frontier expansion ends in a global synchronization/reduction. Keeping edges per worker fixed does not preserve frontier balance. One high-degree hub may be owned by a single partition, while other workers go idle. Heavy remote random accesses, variable frontier sizes, and the number of BFS levels make runtime data-dependent. A stylized bound is `T_P≥Σ_levels max_i(work_{i,level}) + (#levels)·barrier_cost(P)`. For a hub-dominated frontier, `max_i work` may remain large even when total edges scale with `P`.

## Comparative conclusion
These are not mathematical counterexamples to the identity `S=(T_1(W(P)))/(T_P(W(P)))`. They violate the **assumptions** of constant parallel wall time, work proportional to `P`, and bounded serial/communication costs. Successful weak scaling requires growing *useful* domain work while controlling topology, data movement, and skew.
