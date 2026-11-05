# Task 12 — Extending Gustafson With Communication Overhead

## Assumptions
Let serial useful work require `s` time units and let each processor do parallel useful work requiring `p` time units, so the equivalent scaled serial *useful* runtime is `s+Pp`. Model additional **non-overlapped** communication cost `C(P)≥0`, with `C(1)=0`, that is not performed by a sequential solver. Then

`T_parallel(P)=s+p+C(P)`

and the corresponding scaled speedup is

`S_C(P)=[s+Pp]/[s+p+C(P)]`.

When `s+p=1`, `S_C(P)=[P-α(P-1)]/[1+C(P)]`, with `α=s`. Efficiency becomes `E_C(P)=S_C(P)/P = [1-α+α/P]/[1+C(P)]`.

## Communication growth examples
- Tree barriers or reductions: `C(P)=c log₂(P)`, for `c>0`; then `E_C(P)≈(1-α)/[1+c log₂ P]→0` as `P→∞` under this idealized fixed-local-work assumption.
- Geometric or hierarchical communication: `C(P)=c(√P−1)` (so `C(1)=0`); efficiency decays faster, `Θ(P^-1/2)` when `α<1`.
- Fully overlapped communication should be subtracted from *non-overlapped* `C(P)`, not double-counted. Network bandwidth can also impose a throughput-dependent rather than purely latency-dependent cost.

**Alternative measured parameterization:** if time is normalized *after* including communication, the observed serial-looking fraction may include some communication. It is then misleading to add `C` again. The model above explicitly separates non-overlapped transport from useful compute to avoid that error.

**Domain of validity:** a non-negative upper-bound argument for communication-limited speedup; communication may itself occur in serial software, and then `T_1` must be amended consistently. No universal coefficient `c` is implied by the assignment.
