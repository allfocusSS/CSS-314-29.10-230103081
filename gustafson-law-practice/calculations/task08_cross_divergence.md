# Task 08 — Amdahl/Gustafson Cross-Model Divergence at P=128

The exercise uses numerically equal `s_A=α=0.08` for illustration. These are defined on different baselines, so this is **not** a forecast for one identically measured workload.

## Amdahl: fixed-size

`S_A(128)=1/[0.08+(1−0.08)/128] = 1/[0.08+0.0071875] = 1/0.0871875 = 11.469534050×`.

## Gustafson: fixed-time/scaled-size

`S_G(128)=128−0.08(128−1)=128−10.16 = 117.840000000×`.

## Discrepancy

Absolute difference: `Δ=S_G−S_A=106.370465950×`.

Take Amdahl as the explicitly specified percentage reference:

`%Δ_A = [(S_G−S_A)/S_A]×100 = 927.417500%`.

Ratio `S_G/S_A=10.274175000`. (If choosing Gustafson as denominator, the percentage is `90.266858%`; always state the reference.)

## Meaning

Amdahl's uniprocessor work is held fixed and serial time limits useful acceleration. Gustafson increases parallel work with P and measures the overhead fraction in the *parallel* run. Their predictions diverge largely because of changed workload size and how serial fraction is defined, not because one formula mathematically refutes the other. The two numbers cannot be treated as two benchmarks of the same input.
