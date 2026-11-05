# Task 20 — BFS and PageRank on Power-Law Graphs

## Why regular dense linear algebra scales more predictably
Dense GEMM partitions high-arithmetic-intensity, regular blocks; each worker gets similar work and sequential memory access. This helps sustain throughput when increasing matrix dimensions and P. Graph traversals are data-dependent and sparse: each operation may require a remote, unpredictable memory location and much less computation per byte transferred.

## Breadth-first search
Level-synchronous BFS expands a frontier, discovers unvisited neighbors, then synchronizes. On a power-law graph, most vertices have low degree but a few have very high degree: static vertex partitions can leave a single worker processing a hub while the remainder wait. Frontier sizes vary sharply by level; partitioning by edges can improve balance but increases exchange and deduplication. Repeated global barriers and distributed visited-set updates create serial-looking costs that can grow with machine size.

## PageRank
A PageRank iteration is conceptually parallel, but sparse gather/scatter traversals are bandwidth-bound and irregular. Highly connected vertices receive many contributions and can cause atomic contention, skew, and remote all-to-all traffic. Iterative convergence usually entails global residual checks, often with tree reductions. The *number of iterations* can also change with graph structure, so growing edges proportionally with P does not guarantee constant runtime.

## Practical weak scaling evaluation
A credible experiment should report: edges and vertices per worker; graph generator and degree distribution; number and size of BFS frontiers or PageRank iterations; communication bytes/messages; worst/median worker load; elapsed time per iteration; and throughput (visited edges/s or processed edges/s). Compare regular synthetic and power-law graphs at the **same** edges-per-worker baseline. Improvements include balanced vertex/edge partitioning, direction-optimizing BFS, message batching, asynchronous updates where valid, and local graph reordering. None guarantees ideal Gustafson scaling; communication and workload irregularity must be measured.
