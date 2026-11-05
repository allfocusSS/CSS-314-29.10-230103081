# Task 07 — Maximum Tolerable Serial Overhead

Requirement: with `P=8,192` cores, scaled speedup must satisfy `S_G(P)≥7,500`.

`P−α(P−1)≥7,500`

`−α(P−1)≥7,500−P`

Since `P−1=8191>0`, multiplying by −1 reverses inequality:

`α(P−1)≤P−7,500=692`

**Exact bound:** `α_max=692/8191`.

**Decimal bound:** `α_max≈0.084482969112 = 8.448296911%` of observed parallel runtime.

At equality, `S=8,192−(692/8191)×8,191=7,500` exactly, and efficiency is `7,500/8,192=0.915527344 = 91.552734%`. With `α` above this limit, the target is not met *within Gustafson's assumptions*. The serial fraction is measured on the scaled parallel run, not on a fixed-size single-processor baseline.
