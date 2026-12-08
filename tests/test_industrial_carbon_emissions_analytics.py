import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("portfolio_module", Path(__file__).resolve().parents[1] / "industrial-carbon-emissions-analytics" / "main.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class PortfolioTest(unittest.TestCase):
    def test_example(self):
        self.assertEqual(str(module.emissions([("A",100)], {"A":"0.4"})["A"]), "40.0")
