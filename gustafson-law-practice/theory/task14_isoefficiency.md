# Task 14 — Isoefficiency and Gustafson-Compliant Scaling

The classical isoefficiency concept asks how rapidly *useful problem work* `W(P)` must grow to maintain target efficiency `E_0∈(0,1)` as the number of processors grows.

Define sequential useful work `W`, parallel runtime `T_P=(W+T_o(P,W))/P`, and total overhead work `T_o=P T_P-W≥0` when applicable. Then

`E(P)=W/[W+T_o(P,W)]`.

Solving `E(P)≥E_0` gives `W≥[E_0/(1-E_0)]·T_o(P,W)`. This implicit inequality defines the isoefficiency requirement.

## Simple Gustafson-compliant example
Let a constant amount `a>0` of serial work be done once, and per-processor parallel work be `b>0` as `P` increases. Then `W(P)=a+Pb`, `T_P=a+b` (constant), `T_o=P(a+b)-(a+Pb)=(P-1)a`.

Thus `W(P)=Θ(P)` and `T_o=Θ(P)`, so the minimal asymptotic work growth needed for **a chosen feasible efficiency** is `Θ(P)`. Indeed `E(P)=(a+Pb)/[P(a+b)]→b/(a+b)=1-α` with `α=a/(a+b)`.

**Nuance:** `Θ(P)` is *not* a universal isoefficiency function for every program that someone describes using Gustafson's law. If communication yields `T_o=Θ(P log P)` at the relevant workload, constant efficiency may require `W=Ω(P log P)` or may be unattainable under fixed per-core work. Isoefficiency depends on the algorithm's overhead model; Gustafson by itself assumes that favorable behavior rather than proving it.
