import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("portfolio_module", Path(__file__).resolve().parents[1] / "customer-retention-cohort-analytics" / "main.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class PortfolioTest(unittest.TestCase):
    def test_example(self):
        self.assertEqual(module.retention([("A",0),("A",1),("B",0)]), {0:{0:1.0,1:0.5}})
