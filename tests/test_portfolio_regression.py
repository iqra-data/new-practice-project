"""Regression tests for portfolio input handling and demo entry points."""
import importlib.util
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load(name):
    spec = importlib.util.spec_from_file_location("portfolio_regression_" + name.replace("-", "_"), ROOT / name / "main.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

class RobustnessTests(unittest.TestCase):
    def test_retention_empty_and_repeated_visits(self):
        mod = load("customer-retention-cohort-analytics")
        self.assertEqual(mod.retention([]), {})
        self.assertEqual(mod.retention([("A", 0), ("A", 0), ("A", 1)]), {0: {0: 1.0, 1: 1.0}})

    def test_quality_missing_and_nonfinite(self):
        mod = load("data-quality-validation-pipeline")
        self.assertEqual(mod.validate([{"amount": 1}, {"id": "x", "amount": float("nan")}]),
                         [(0, "missing_id"), (1, "invalid_amount")])

    def test_sql_rejects_negative_revenue(self):
        import sqlite3
        mod = load("sql-revenue-performance-analytics")
        with self.assertRaises(sqlite3.IntegrityError):
            mod.summarize([("A", -1)])

    def test_emissions_rejects_negative_factor(self):
        mod = load("industrial-carbon-emissions-analytics")
        with self.assertRaises(ValueError):
            mod.emissions([("A", 1)], {"A": -1})

    def test_llm_metrics_empty_and_no_overlap(self):
        mod = load("llm-response-evaluation-metrics")
        self.assertIsNone(mod.evaluate([]))
        self.assertEqual(mod.token_f1("abc", "xyz"), 0.0)

    def test_all_project_entry_points(self):
        for folder in ("customer-retention-cohort-analytics", "data-quality-validation-pipeline",
                       "sql-revenue-performance-analytics", "industrial-carbon-emissions-analytics",
                       "llm-response-evaluation-metrics"):
            with self.subTest(folder=folder):
                result = subprocess.run([sys.executable, str(ROOT / folder / "main.py")],
                                        capture_output=True, text=True, timeout=15)
                self.assertEqual(result.returncode, 0, result.stderr)
