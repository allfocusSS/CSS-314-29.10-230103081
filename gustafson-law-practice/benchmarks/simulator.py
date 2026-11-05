#!/usr/bin/env python3
"""Task 21: symbolic Amdahl/Gustafson curves, tabular CSV, overlay plots."""
from __future__ import annotations
import argparse
import csv
from pathlib import Path


def amdahl(p: int, serial: float) -> float:
    return 1.0 / (serial + (1.0 - serial) / p)


def gustafson(p: int, alpha: float) -> float:
    return p - alpha * (p - 1)


def parse_cores(value: str) -> list[int]:
    """Comma-separated counts, colon range start:stop:multiplier, or 'powers'."""
    if value.lower() == 'powers':
        return [2**i for i in range(17)]  # 1 .. 65536
    if ':' in value:
        start, stop, multiplier = (int(i) for i in value.split(':'))
        if multiplier <= 1 or start < 1 or stop < start:
            raise ValueError('Expected positive start:stop:multiplier (multiplier>1)')
        result = []
        while start <= stop:
            result.append(start)
            start *= multiplier
        return result
    return [int(x.strip()) for x in value.split(',')]


def parse_fractions(value: str) -> list[float]:
    return [float(x.strip()) for x in value.split(',')]


def simulate(cores: list[int], fractions: list[float]) -> list[dict]:
    if not cores or not fractions:
        raise ValueError('At least one core count and serial fraction are required.')
    if any(p < 1 or p > 65536 for p in cores):
        raise ValueError('Core counts must be between 1 and 65,536.')
    if any(not (0.001 <= s <= 0.20) for s in fractions):
        raise ValueError('Serial fractions must lie within [0.001, 0.20].')
    rows = []
    for s in fractions:
        for p in sorted(set(cores)):
            sa = amdahl(p, s)
            sg = gustafson(p, s)
            rows.append(dict(processors=p, serial_fraction=s, ideal_speedup=p,
                             amdahl_speedup=sa, gustafson_speedup=sg,
                             amdahl_efficiency=sa / p, gustafson_efficiency=sg / p))
    return rows


def write_csv(rows: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def plot_rows(rows: list[dict], path: Path) -> None:
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
    except ImportError as err:
        raise SystemExit('Plots require matplotlib: python -m pip install -r requirements.txt') from err
    path.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(9.5, 6.2), layout='constrained')
    cores = sorted(set(int(r['processors']) for r in rows))
    ax.plot(cores, cores, color='0.30', linestyle=':', label='Ideal P', linewidth=1.7)
    for s in sorted(set(float(r['serial_fraction']) for r in rows)):
        subset = [r for r in rows if r['serial_fraction'] == s]
        ps = [r['processors'] for r in subset]
        ax.plot(ps, [r['gustafson_speedup'] for r in subset], label=f'Gustafson, α={s:g}', linewidth=2)
        ax.plot(ps, [r['amdahl_speedup'] for r in subset], label=f'Amdahl, s={s:g}', linestyle='--', linewidth=1.6)
    ax.set(xlabel='Processors P', ylabel='Speedup (model-specific baseline)',
           title='Strong scaling (Amdahl) vs weak scaling (Gustafson)')
    ax.set_xscale('log', base=2)
    ax.grid(alpha=0.25)
    ax.legend(loc='upper left', fontsize=8)
    fig.savefig(path, dpi=220)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cores', default='powers', help="Comma list, 'powers', or '1:65536:2'")
    parser.add_argument('--fractions', default='0.001,0.01,0.04,0.08,0.20',
                        help='Comma-separated serial fractions between 0.001 and 0.20')
    parser.add_argument('--csv', default='benchmarks/simulator_results.csv')
    parser.add_argument('--plot', default='benchmarks/plots/task21_models.png')
    args = parser.parse_args()
    try:
        rows = simulate(parse_cores(args.cores), parse_fractions(args.fractions))
    except ValueError as err:
        parser.error(str(err))
    write_csv(rows, Path(args.csv))
    plot_rows(rows, Path(args.plot))
    print(f"Wrote {len(rows)} rows to {args.csv}; plot: {args.plot}")
    print('Note: identical numeric serial fractions are illustrative; model baselines differ.')


if __name__ == '__main__':
    main()
