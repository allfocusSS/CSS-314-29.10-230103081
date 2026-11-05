#!/usr/bin/env python3
"""Task 23: summarize 5+ runs and least-squares fit of Gustafson's alpha."""
from __future__ import annotations
import argparse
import csv
import json
import math
from pathlib import Path
import statistics


def read_records(path: Path) -> dict[int, list[float]]:
    groups: dict[int, list[float]] = {}
    with path.open(newline='', encoding='utf-8') as file:
        for r in csv.DictReader(file):
            n = int(r['processors'])
            groups.setdefault(n, []).append(float(r['wall_seconds']))
    if len(groups) < 5 or 1 not in groups:
        raise ValueError('Need at least 5 processor counts, including P=1.')
    if any(len(v) < 5 for v in groups.values()):
        raise ValueError('Need at least 5 timed runs for every processor count.')
    return groups


def analyze(groups: dict[int, list[float]]) -> tuple[list[dict], dict]:
    base = statistics.mean(groups[1])
    base_sem = statistics.stdev(groups[1]) / math.sqrt(len(groups[1]))
    rows = []
    for p, values in sorted(groups.items()):
        mean = statistics.mean(values)
        std = statistics.stdev(values)
        sem = std / math.sqrt(len(values))
        # Same-size-per-worker workload => estimated scaled one-core time is P*T(1).
        speedup = p * base / mean
        # First-order error propagation. Baseline is shared, so points correlated.
        speedup_sem = 0.0 if p == 1 else speedup * math.hypot(base_sem/base, sem/mean)
        rows.append(dict(processors=p, repeats=len(values),
                         mean_seconds=mean, std_seconds=std, sem_seconds=sem,
                         scaled_speedup=speedup, scaled_speedup_sem=speedup_sem,
                         observed_efficiency=speedup/p,
                         serial_fraction_from_point='' if p == 1 else (p-speedup)/(p-1)))
    # Closed-form least squares: minimize sum_i (S_i - P_i + alpha(P_i-1))².
    numer = sum((r['processors'] - 1) * (r['processors'] - r['scaled_speedup'])
                for r in rows if r['processors'] > 1)
    denom = sum((r['processors'] - 1)**2 for r in rows if r['processors'] > 1)
    alpha = numer / denom
    rmse = math.sqrt(sum((r['scaled_speedup'] -
                          (r['processors'] - alpha*(r['processors'] - 1)))**2
                         for r in rows)/len(rows))
    fit = dict(alpha_unconstrained=alpha, fit_rmse_speedup=rmse,
               regression='min Σ[S_observed(P) - (P - alpha(P-1))]^2; intercept fixed by S(1)=1',
               baseline_single_process_mean_seconds=base,
               baseline_single_process_sem_seconds=base_sem,
               speedup_definition='P*mean(T1)/mean(TP) for P times more integration samples',
               units='seconds; speedup dimensionless',
               note='Unconstrained alpha may be negative or >1 from noise, oversubscription, or violated model assumptions. Do not hide it with clipping.')
    return rows, fit


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv', default='benchmarks/results.csv')
    parser.add_argument('--summary', default='benchmarks/summary.csv')
    parser.add_argument('--fit', default='benchmarks/fit_results.json')
    args = parser.parse_args()
    try:
        rows, fit = analyze(read_records(Path(args.csv)))
    except (OSError, ValueError) as err:
        parser.error(str(err))
    path = Path(args.summary)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    fit_path = Path(args.fit)
    fit_path.parent.mkdir(parents=True, exist_ok=True)
    fit_path.write_text(json.dumps(fit, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print(f"Fitted α={fit['alpha_unconstrained']:.7f}; RMSE={fit['fit_rmse_speedup']:.5f}")
    print(f'Summary: {path}; fit: {fit_path}')


if __name__ == '__main__':
    main()
