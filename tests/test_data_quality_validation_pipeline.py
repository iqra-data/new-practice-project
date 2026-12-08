import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("portfolio_module", Path(__file__).resolve().parents[1] / "data-quality-validation-pipeline" / "main.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class PortfolioTest(unittest.TestCase):
    def test_example(self):
        self.assertEqual(module.validate([{"id":"A","amount":1},{"id":"A","amount":-1}]), [(1,"duplicate_id"),(1,"invalid_amount")])
