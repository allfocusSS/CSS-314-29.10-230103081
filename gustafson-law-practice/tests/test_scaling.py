"""Reproducible standard-library checks for Tasks 06–10 and 21–23."""
from __future__ import annotations
import math
from pathlib import Path
import unittest

from benchmarks.simulator import amdahl, gustafson, parse_cores, simulate
from benchmarks.fit_gustafson import analyze
from benchmarks.weak_scale_bench.benchmark import integrate_chunk

ROOT = Path(__file__).resolve().parents[1]


class ScalingTests(unittest.TestCase):
    def test_boundary_values(self):
        for p in (1, 16, 128, 1024, 65536):
            self.assertAlmostEqual(gustafson(p, 0), p)
            self.assertAlmostEqual(gustafson(p, 1), 1)
            self.assertAlmostEqual(gustafson(1, .04), 1)
            self.assertAlmostEqual(amdahl(1, .08), 1)

    def test_task06(self):
        self.assertAlmostEqual(gustafson(16, .04), 15.4)
        self.assertAlmostEqual(gustafson(1024, .04), 983.08)
        self.assertAlmostEqual(gustafson(16384, .04) / 16384, .96 + .04/16384)

    def test_task07_threshold(self):
        p = 8192
        alpha = 692/8191
        self.assertAlmostEqual(gustafson(p, alpha), 7500)
        self.assertLess(gustafson(p, alpha + 1e-4), 7500)

    def test_task08(self):
        self.assertAlmostEqual(gustafson(128, .08), 117.84)
        self.assertAlmostEqual(amdahl(128, .08), 1/(.08+.92/128))

    def test_task09(self):
        self.assertAlmostEqual(gustafson(512, .08), 471.12)
        self.assertAlmostEqual(gustafson(2048, .08), 1884.24)

    def test_task10_integer_cube(self):
        for p in (64,512):
            n = int((32 * (2**30) * p / 8) ** (1/3))
            cap = 32 * (2**30) * p // 8
            self.assertLessEqual(n**3, cap)
            self.assertGreater((n+1)**3, cap)

    def test_simulator(self):
        self.assertEqual(parse_cores('powers')[0], 1)
        self.assertEqual(parse_cores('powers')[-1], 65536)
        self.assertEqual(len(simulate([1,2,4],[.001,.2])),6)
        with self.assertRaises(ValueError):
            simulate([0], [.1])
        with self.assertRaises(ValueError):
            simulate([5], [.9])

    def test_regression_exact_input(self):
        alpha=.135
        pvalues=(1,2,3,4,5)
        # T(P) = P*T1 / [P-alpha(P-1)] yields exact Gustafson scaled speedup.
        groups={p: [0.2*p/gustafson(p,alpha)]*5 for p in pvalues}
        rows, fit = analyze(groups)
        self.assertEqual(len(rows),5)
        self.assertAlmostEqual(fit['alpha_unconstrained'],alpha,places=10)
        self.assertLess(fit['fit_rmse_speedup'],1e-10)

    def test_integrate(self):
        value=integrate_chunk((1000,0))
        self.assertTrue(math.isfinite(value))
        self.assertTrue(.65 < value < .95)

    def test_all_task_deliverables(self):
        required = [
            'theory/task01_scaling_models.md','theory/task02_derivation.md',
            'theory/task03_serial_invariance.md','theory/task04_asymptotic_limits.md',
            'theory/task05_historical_ncube.md',
            'calculations/task06_parametric_table.md',
            'calculations/task07_tolerable_serial.md',
            'calculations/task08_cross_divergence.md',
            'calculations/task09_multicomponent.md',
            'calculations/task10_memory_growth.md',
            'theory/task11_sun_ni_comparison.md',
            'theory/task12_communication_penalty.md',
            'theory/task13_failure_cases.md','theory/task14_isoefficiency.md',
            'theory/task15_energy_scaling.md',
            'calculations/task16_gemm_scaling.md',
            'calculations/task17_stencil_scaling.md',
            'analysis/task18_nbody_scaling.md',
            'analysis/task19_monte_carlo.md',
            'analysis/task20_graph_processing.md',
            'benchmarks/simulator.py',
            'benchmarks/weak_scale_bench/benchmark.py',
            'benchmarks/results.csv',
            'benchmarks/fit_gustafson.py',
            'plots/scaling_comparison.png',
            'plots/scaling_comparison.pdf',
            'analysis/task24_hardware_audit.md',
            'README.md',
        ]
        for name in required:
            with self.subTest(name=name):
                self.assertTrue((ROOT/name).is_file(),name)


if __name__ == '__main__':
    unittest.main()
