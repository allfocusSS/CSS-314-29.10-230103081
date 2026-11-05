#!/usr/bin/env python3
"""Task 22: deterministic CPU integration; fixed work per process (weak scaling)."""
from __future__ import annotations
import argparse
import csv
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timezone
import json
import math
import os
from pathlib import Path
import platform
import subprocess
import time


def integrate_chunk(task: tuple[int, int]) -> float:
    """Fixed-cost deterministic midpoint integration of f(x)=sin(x)+x² over [0,1].

    Each worker receives k summands; shifted bins create distinct valid chunks.
    The sum is not intended as a scalable global quadrature accuracy experiment;
    it is intentionally a reproducible CPU-bound numerical workload.
    """
    k, worker_id = task
    offset = (worker_id * 0.6180339887498949) % 1.0
    step = 1.0 / k
    total = 0.0
    for j in range(k):
        x = ((j + 0.5) * step + offset) % 1.0
        total += math.sin(x) + x * x
    return total / k


def parse_worker_counts(value: str) -> list[int]:
    count = os.cpu_count() or 1
    if value == 'all':
        return list(range(1, count + 1))
    if value == 'powers':
        seq = [1]
        while seq[-1] * 2 < count:
            seq.append(seq[-1] * 2)
        if seq[-1] != count:
            seq.append(count)
        return seq
    return sorted(set(int(v) for v in value.split(',')))


def host_info() -> dict:
    data = {
        'timestamp_utc': datetime.now(timezone.utc).isoformat(),
        'platform': platform.platform(),
        'system': platform.system(),
        'machine': platform.machine(),
        'python': platform.python_version(),
        'logical_cpu_count_os': os.cpu_count(),
        'cpu_model': 'Unknown',
        'cache_hierarchy': 'Unavailable',
        'memory_channels': 'Not reliably detectable from portable userspace',
        'measurement_environment': 'This machine, not necessarily the submitter\'s local computer',
    }
    if hasattr(os, 'sched_getaffinity'):
        data['cpus_in_affinity'] = len(os.sched_getaffinity(0))
    if Path('/sys/fs/cgroup/cpu.max').is_file():
        data['cgroup_cpu_max'] = Path('/sys/fs/cgroup/cpu.max').read_text().strip()
    try:
        if platform.system() == 'Darwin':
            data['cpu_model'] = subprocess.check_output(['sysctl', '-n', 'machdep.cpu.brand_string'],
                                                         text=True, timeout=2).strip()
            for label, field in [('hw.l1icachesize', 'L1_instruction_bytes'),
                                 ('hw.l1dcachesize', 'L1_data_bytes'),
                                 ('hw.l2cachesize', 'L2_bytes'), ('hw.l3cachesize', 'L3_bytes')]:
                try:
                    data[field] = subprocess.check_output(['sysctl', '-n', label], text=True, timeout=2).strip()
                except (OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired):
                    pass
        elif Path('/proc/cpuinfo').is_file():
            txt = Path('/proc/cpuinfo').read_text(errors='replace')
            for line in txt.splitlines():
                if line.startswith('model name') or line.startswith('Hardware'):
                    data['cpu_model'] = line.split(':', 1)[-1].strip()
                    break
            cache_root = Path('/sys/devices/system/cpu/cpu0/cache')
            if cache_root.exists():
                caches = []
                for d in sorted(cache_root.glob('index*')):
                    try:
                        caches.append(f"L{(d/'level').read_text().strip()} "
                                      f"{(d/'type').read_text().strip()} "
                                      f"{(d/'size').read_text().strip()}")
                    except OSError:
                        continue
                data['cache_hierarchy'] = '; '.join(caches) or 'Unavailable'
    except (OSError, subprocess.TimeoutExpired):
        pass
    return data


def benchmark(workers: list[int], k: int, repeats: int, warmup: int) -> list[dict]:
    if not workers or any(n < 1 or n > (os.cpu_count() or 1) for n in workers):
        raise ValueError('Worker count must be 1..os.cpu_count().')
    if repeats < 5 or k < 1 or warmup < 0:
        raise ValueError('Need at least 5 independent measured runs, k≥1 and warmup≥0.')
    rows = []
    for p in workers:
        with ProcessPoolExecutor(max_workers=p) as pool:
            for i in range(warmup):
                list(pool.map(integrate_chunk, [(k, idx + i) for idx in range(p)]))
            for iteration in range(1, repeats + 1):
                start = time.perf_counter()
                values = list(pool.map(integrate_chunk, [(k, idx + iteration) for idx in range(p)]))
                duration = time.perf_counter() - start
                rows.append(dict(processors=p, samples_per_worker=k,
                                 total_samples=p*k, run=iteration, wall_seconds=f'{duration:.9f}',
                                 checksum=f'{sum(values):.12f}'))
                print(f'{p:2d} workers, run {iteration:2d}: {duration:.5f}s', flush=True)
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers', default='all', help="'all', 'powers', or e.g. 1,2,3,4,5")
    parser.add_argument('--k', type=int, default=1_200_000, help='Constant iterations per process')
    parser.add_argument('--runs', type=int, default=5, help='Independent recorded runs (minimum 5)')
    parser.add_argument('--warmup', type=int, default=1, help='Untimed warmup rounds per pool')
    parser.add_argument('--csv', default='benchmarks/results.csv')
    parser.add_argument('--hardware', default='benchmarks/hardware.json')
    args = parser.parse_args()
    try:
        workers = parse_worker_counts(args.workers)
        rows = benchmark(workers, args.k, args.runs, args.warmup)
    except ValueError as err:
        parser.error(str(err))
    path = Path(args.csv)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    info = host_info()
    info.update(workers_tested=workers, samples_per_worker=args.k, runs=args.runs,
                warmup_rounds=args.warmup, parallel_backend='ProcessPoolExecutor (multiprocessing)',
                time_method='perf_counter around task dispatch through completion; workers prewarmed')
    hw_path = Path(args.hardware)
    hw_path.parent.mkdir(parents=True, exist_ok=True)
    hw_path.write_text(json.dumps(info, indent=2, ensure_ascii=False) + '\n')
    print(f'Wrote {len(rows)} rows: {path}; host data: {hw_path}')


if __name__ == '__main__':
    main()
