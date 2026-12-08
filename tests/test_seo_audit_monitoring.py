import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("seo_tracker", ROOT / "seo-audit-monitoring/main.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class SEOTests(unittest.TestCase):
    def test_sample(self):
        report = module.summarize(module.load_audits(ROOT / "seo-audit-monitoring/sample_audits.csv"))
        self.assertEqual(report["https://example.com"]["changes"]["health_score"], 13)
        self.assertEqual(report["https://example.com"]["regressions"], [])
        self.assertIn("broken_links", report["https://example.org"]["regressions"])

    def test_invalid(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "audit.csv"
            path.write_text("website,date,health_score,broken_links,missing_titles,missing_descriptions,lcp_ms\nhttps://example.com,2026-12-01,101,0,0,0,1000\n")
            with self.assertRaises(ValueError):
                module.load_audits(path)

    def test_first_audit(self):
        from datetime import date
        report = module.summarize({"https://example.com": {date(2026, 12, 1): dict.fromkeys(module.METRICS, 0)}})
        self.assertIsNone(report["https://example.com"]["changes"])
