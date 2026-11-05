# Task 15 — Energy and Power Proportionality

Let total parallel runtime be `T`; `s+p=1` are the fractions devoted to serial and parallel stages. Assume all `P` nodes remain powered for the whole run. Let each node draw `P_idle` watts at idle and an **additional** `P_active` watts while computing (so active draw is `P_idle+P_active`). During the serial stage one node computes; during the parallel stage all `P` nodes compute.

- Cluster static/idle energy: `E_idle=P·P_idle·T`.
- Dynamic serial-stage energy: `E_serial=P_active·sT`.
- Dynamic parallel-stage energy: `E_parallel=P·P_active·pT`.

Therefore **`E_P=T[P·P_idle+P_active(s+Pp)]`** joules. A one-node baseline doing its *smaller*, one-node weak-scaled workload for the same time `T` consumes `E_1=T(P_idle+P_active)` (fully computing throughout). The energy ratio is

`E_P/E_1=[P P_idle+P_active(s+Pp)]/[P_idle+P_active]`.

Example: `P_idle=40 W`, `P_active=60 W`, `s=0.04`, `p=0.96`, `T=10 s`, `P=64`: `E_P=10[64·40+60(0.04+64·0.96)]=62,488 J` versus `E_1=1,000 J`. Different total useful work is performed (`S_G(64)=61.48×`). The ratio in energy must **not** be construed as fixed-size energy overhead.

**Energy per unit useful work:** with constant per-operation efficiency, `E_P/S_G(P)` can be compared to `E_1`; idle/static power and actual system power states matter. Power gating serial-stage idle processors would change the expression. Real nodes also draw communication, DRAM, cooling, and interconnect power, so this is an explicitly simplified model.
