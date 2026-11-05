# Task 04 — Asymptotic Parallel Efficiency

For Gustafson's constant-`α` model (`0≤α≤1`):

`E_G(P)=S_G(P)/P=[P-α(P-1)]/P=1-α+α/P`.

Because `lim_{P→∞}(α/P)=0`, **`lim_{P→∞} E_G(P)=1-α`**. If `α=0`, limiting efficiency is 1; for `α=0.04`, it is 0.96; at `α=1`, it is 0. The difference from the limit at finite `P` is exactly `E_G(P)-(1-α)=α/P`.

For Amdahl fixed-size scaling, use a fixed uniprocessor serial fraction `s_A>0`:

`E_A(P)=S_A(P)/P=1/[P s_A+(1-s_A)]`.

Its denominator diverges as `P→∞`, so **`lim_{P→∞} E_A(P)=0` for `s_A>0`**. At `s_A=0`, `E_A(P)=1` and the limit is 1; do not apply the positive-serial proof to this boundary case.

**Why the difference?** Amdahl keeps total work fixed; added resources eventually sit idle. Gustafson adds useful work proportionally and assumes roughly fixed serial-time fraction. Neither limit applies directly when the actual measured serial fraction `α(P)` changes: then `E_G(P)=1-α(P)+α(P)/P` and its limit depends on `lim α(P)` if that limit exists.
