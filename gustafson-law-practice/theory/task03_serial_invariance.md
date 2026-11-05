# Task 03 — The Serial Fraction Frame-of-Reference Paradox

The apparent paradox: Amdahl says 0.4% serial work caps speedup near `1/0.004=250`, while a 1024-processor application might achieve scaled speedup about `1020`. These statements compare **different workloads and denominators**.

Suppose the parallel machine spends `a` time on serial work and `b` time on local parallel work, so its observed serial fraction is `α_P=a/(a+b)`. The scaled workload's *one-processor* time would be `a+Pb`. Therefore its **fixed-workload uniprocessor serial fraction** is `s_A(W(P))=a/(a+Pb) = α_P/[α_P+P(1-α_P)]`, often much smaller than `α_P`.

Applying Amdahl **correctly to that scaled workload** yields

`S_A(P;W(P)) = 1/[s_A(W(P))+(1-s_A(W(P)))/P]`
`= (a+Pb)/(a+b) = S_G(P)`.

**Example:** `P=1024`, `a=0.004`, `b=0.996` on the parallel computer, normalized to 1. Then `s_A(W(P))=0.004/(0.004+1024×0.996)≈3.922×10^-6`; the Amdahl bound for this larger workload is ~254,976, **not** 250. Actual scaled speedup is `(0.004+1024×0.996)/1=1019.908`. The bound is not attained because the number of processors is finite. Amdahl with `s_A=0.004` would instead refer to a fixed workload whose uniprocessor serial fraction is 0.4%.

**Caveat:** Observing a small fraction on one large run does not prove `α_P` stays small for *all* larger `P`; synchronization, network contention, initialization, and I/O may worsen. Gustafson changes the question and baseline rather than disproving Amdahl's mathematical identity.
