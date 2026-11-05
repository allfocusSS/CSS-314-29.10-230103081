#!/usr/bin/env python3
"""Task 24: save high-resolution PNG and vector PDF with model and empirical curves."""
from __future__ import annotations
import argparse
import csv
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--summary', default='benchmarks/summary.csv')
    parser.add_argument('--fit', default='benchmarks/fit_results.json')
    parser.add_argument('--output', default='plots/scaling_comparison')
    args = parser.parse_args()
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
    except ImportError as err:
        parser.error('Matplotlib required; run pip install -r requirements.txt')
    with Path(args.summary).open(newline='', encoding='utf-8') as file:
        rows = list(csv.DictReader(file))
    fit = json.loads(Path(args.fit).read_text(encoding='utf-8'))
    alpha = float(fit['alpha_unconstrained'])
    p = sorted(int(r['processors']) for r in rows)
    byp = {int(r['processors']): r for r in rows}
    empirical = [float(byp[k]['scaled_speedup']) for k in p]
    sem = [float(byp[k]['scaled_speedup_sem']) for k in p]
    theoretical = [k-alpha*(k-1) for k in p]
    # Sharing the numeric serial fraction is an illustrative comparison,
    # not a claim the Amdahl serial fraction has been measured independently.
    amdahl = [1/(alpha+(1-alpha)/k) if alpha+(1-alpha)/k>0 else float('nan') for k in p]
    fig, ax = plt.subplots(figsize=(10, 6.5), layout='constrained')
    ax.plot(p, p, linestyle=':', linewidth=2, color='0.25', label='Ideal linear P')
    ax.plot(p, theoretical, linewidth=2.2, label=f'Gustafson fit α={alpha:.4f}')
    ax.errorbar(p, empirical, yerr=sem, fmt='o', markersize=6, capsize=4,
                elinewidth=1.5, label='Measured scaled speedup ± 1 SEM')
    ax.plot(p, amdahl, linestyle='--', linewidth=2, label='Amdahl (same numeric fraction; illustrative)')
    ax.set(xlabel='Worker processes P', ylabel='Scaled speedup / model speedup',
           title='Weak-scaling benchmark: empirical vs. theoretical models')
    ax.set_xticks(p)
    ax.grid(alpha=0.25)
    ax.legend(loc='best', fontsize=8)
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out.with_suffix('.png'), dpi=300)
    fig.savefig(out.with_suffix('.pdf'))
    plt.close(fig)
    print(f'Wrote {out.with_suffix(".png")} and {out.with_suffix(".pdf")}')


if __name__ == '__main__':
    main()
