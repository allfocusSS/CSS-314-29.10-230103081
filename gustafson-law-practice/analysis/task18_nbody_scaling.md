# Task 18 — N-Body Gravitational Algorithms Under Weak Scaling

We compare per-iteration arithmetic under ideal load distribution. The assignment does **not** specify an implementation or which setup stages are serial; serial-fraction trends depend on those assumptions.

| Algorithm | Aggregate useful work | Ideal compute time on P | Particle growth for constant compute time |
|---|---|---|---|
| Direct all-pairs | `Θ(N²)` | `Θ(N²/P)` | `N(P)=Θ(P^(1/2))` |
| Barnes–Hut tree code | `Θ(N log N)` (for appropriate accuracy/data distribution) | `Θ(N log N/P)` | `N(P) log N(P)=Θ(P)`; equivalently `N(P)=Θ(P/log P)` asymptotically |

**Direct:** Fixing compute time requires `N(P)=N₁√P`. Local pair calculations are abundant, but particle distribution and force accumulation introduce communication. If a necessary initial stage remains **serial `T_s(N)=aN`**, then `T_s(P)∝√P` while ideal parallel compute time remains constant; therefore `α(P)=T_s(P)/[T_s(P)+T_parallel]→1`, so fixed-time weak scaling ultimately fails. With distributed input construction and reductions, the answer can differ.

**Barnes–Hut:** If baseline `N₁` is known, solve the idealized work balance `N(P) ln N(P)=P N₁ ln N₁`. Let `K=P N₁ ln N₁` and Lambert's `W` satisfy `W(K)e^{W(K)}=K`. Then **`N(P)=K/W(K)`**. If building the tree were fully serial `Θ(N log N)`, that stage would also scale as `Θ(P)`, dramatically increasing serial share. Actual distributed implementations parallelize tree creation and traversal but incur tree exchange, variable particle interactions, and irregular load imbalance; communication typically plays a greater role than in local all-pairs force arithmetic.

**Comparison:** Direct all-pairs exposes enormous arithmetic parallelism but higher `N²` work; Barnes–Hut reduces total arithmetic but its sparse, hierarchical interactions make fixed overhead assumptions harder. A qualitative assertion that one has a higher serial fraction **for all P and implementations** is unjustified; report observed `α(P)` only after specifying partitioning, tree build and exchange strategy, and data distribution.
