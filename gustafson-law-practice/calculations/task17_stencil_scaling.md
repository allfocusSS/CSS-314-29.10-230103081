# Task 17 — 7-Point 3D Stencil Surface-to-Volume Scaling

Consider `N×N×N` total grid points and `P` processors. Per time step, work is `Θ(N³)` and **external** boundary surface is `Θ(N²)`; each subdomain also exchanges halo data on its **internal** boundaries.

## Global domain weak scaling
For fixed grid cells per core `k=N³/P`, set `N(P)=N_1 P^(1/3)`. Then:

- Total domain volume: `V=N³=Θ(P)`.
- Surface of the **outermost** cube: `A_outer=6N²=Θ(P^(2/3))`.
- Global external surface-to-volume ratio: `A_outer/V=6/N=Θ(P^(-1/3))` (improves).

## Important local communication correction
For a regular 3D processor decomposition, each worker owns an approximately cubic subdomain of side `n_local=N/P^(1/3)`. Under weak scaling `n_local=N_1` stays **constant**. Its six halo faces contain approximately `6n_local²` cells and local computation requires `n_local³` updates, so

`halo_bytes/local_flops ∝ 6n_local²/n_local³ = 6/n_local = Θ(1)`.

Thus the **global external** surface/volume improves, but **per-worker interprocess communication/computation does not automatically improve**. With a fixed global grid (strong scaling), `n_local=N_1/P^(1/3)`, so the local halo/work ratio worsens like `P^(1/3)`.

## Additional obstacles
Global reductions/barriers may rise in cost as `log P`; a system's network bisection bandwidth may limit simultaneous halo traffic. The total *number* of interprocessor faces grows with P even though each worker's local halo stays constant. Therefore near-constant weak-scaling runtime requires both stable local halo costs and manageable global synchronization.
