import importlib.util
import unittest
from pathlib import Path
from unittest.mock import patch
spec = importlib.util.spec_from_file_location("live_scan", Path(__file__).resolve().parents[1] / "seo-audit-monitoring/live_scan.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class LiveScanTests(unittest.TestCase):
    def test_html(self):
        result = module.analyze_html('<title>Example</title><meta name="description" content="Test"><h1>Hi</h1><img src="a"><img alt=""><a href="/">Home</a>')
        self.assertEqual(result["title"], "Example")
        self.assertEqual(result["description"], "Test")
        self.assertEqual(result["images_missing_alt"], 1)
        self.assertEqual(result["h1_count"], 1)
    def test_private_address(self):
        with patch.object(module.socket, "getaddrinfo", return_value=[(0,0,0,"",("127.0.0.1",80))]):
            with self.assertRaises(ValueError):
                module.scan("http://localhost")
    def test_invalid_scheme(self):
        with self.assertRaises(ValueError):
            module.scan("file:///etc/passwd")
