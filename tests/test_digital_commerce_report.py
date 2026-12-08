import importlib.util
import unittest
from pathlib import Path
root = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("commerce", root / "digital-commerce-performance-report/main.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class CommerceTests(unittest.TestCase):
    def test_sample(self):
        report = module.analyze(root / "digital-commerce-performance-report/sample.csv")
        self.assertEqual(report["overall"]["orders"], 230)
        self.assertEqual(report["overall"]["revenue_eur"], "14610.00")
        self.assertEqual(report["channels"]["Organic"]["search_ctr_pct"], 5.5)
        self.assertIsNone(report["channels"]["Paid"]["search_ctr_pct"])
