# Task 02 — First-Principles Derivation of Scaled Speedup

**Given:** Run a *scaled* workload on `P` processors. Normalize parallel-machine time to `T_P=s+p=1`, where `s` is time in inherently serial sections and `p` is wall-clock time in fully parallel sections. Assume equal-rate workers, perfect division of parallel work, and no omitted extra costs.

1. A serial part cannot be accelerated: equivalent time on one processor is `T_{1,serial}=s`.
2. Each of `P` processors performs useful work for duration `p` in the parallel section. Total processor-work is `Pp` units of single-processor time.
3. The equivalent sequential runtime of **this scaled problem** is therefore `T_1(W(P))=s+Pp`.
4. Define scaled speedup against that larger *same problem*: `S_G(P)=T_1(W(P))/T_P=(s+Pp)/(s+p)`.
5. Since `s+p=1`, `S_G(P)=s+Pp`.
6. Substituting `p=1-s`, `S_G(P)=s+P(1-s)=P-s(P-1)`.
7. Define the serial fraction measured *on the parallel machine*, `α=s/(s+p)=s`; hence `S_G(P)=P-α(P-1)`.
8. For unnormalized times `t_s` and `t_p`, the equivalent general expression is `[t_s+Pt_p]/[t_s+t_p]`, with `α=t_s/(t_s+t_p)`.

**Consistency:** `S_G(1)=1`; `α=0` gives `P`; `α=1` gives `1`; `0≤α≤1` ensures `1≤S_G(P)≤P`.

**Important:** `s` in this derivation is a *parallel-run fraction*. The symbol `s` in the Amdahl fixed-size expression denotes a **different baseline**, the fraction on one processor with the unscaled workload. Equating them is only an illustrative parameter choice, not a physical identity.
