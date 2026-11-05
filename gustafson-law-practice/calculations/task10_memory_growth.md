# Task 10 — Memory Ceilings for a 3D Grid

**Given:** `P` identical nodes, each with `32 GB` (treated as **32 GiB = 32×2³⁰ bytes** in the numerical example). Aggregate memory capacity `M_max(P)=P×32 GiB`. Assume a cubic grid of edge `N` with `b` bytes **per grid point** for all active arrays, so `M_grid(N)=b N³`.

Capacity condition: `b N³≤32×2³⁰ P`, hence

**`N_max(P)=⌊[32×2³⁰×P/b]^(1/3)⌋`**.

The sheet does **not** provide `b`; there is no unique numerical N without a data-layout assumption. For an *illustrative, optimistic* single double-precision array `b=8 bytes/point`:

| Nodes P | Total nominal RAM | Maximum grid cells `32×2³⁰×P/8` | Max integer edge N |
|---:|---:|---:|---:|
| 64 | 2048 GiB | 274,877,906,944 | **6,501** |
| 512 | 16,384 GiB | 2,199,023,255,552 | **13,003** |

Theoretical edge ratio is `(512/64)^(1/3)=2`: increasing nodes eightfold doubles the linear grid dimension; **grid volume** grows 8×. Discrete floors make actual integer counts slightly different. Real solvers keep multiple fields, halos, ghost cells, working buffers, MPI metadata, OS memory, and replication; all reduce N_max. Set `b` to the actual memory-per-cell and reserve headroom to obtain deployable limits. If the assignment means decimal GB (10⁹ bytes), recompute with 32×10⁹ rather than silently mixing units.
