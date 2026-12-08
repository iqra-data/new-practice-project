import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("portfolio_module", Path(__file__).resolve().parents[1] / "llm-response-evaluation-metrics" / "main.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class PortfolioTest(unittest.TestCase):
    def test_example(self):
        self.assertAlmostEqual(module.token_f1("Paris France","Paris"), 2/3)
