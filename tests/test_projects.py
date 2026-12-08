"""Run with python -m unittest discover -s tests -v."""
import secrets
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

from projects.secure_credential_and_token_demo import hash_password, issue_token, validate_token, verify_password
from projects.personal_finance_spending_analytics import add_expense, totals
from projects.document_text_frequency_analytics import analyze


class ProjectTests(unittest.TestCase):
    def test_expenses(self):
        with tempfile.TemporaryDirectory() as directory:
            file = Path(directory) / "expenses.csv"
            add_expense(file, "Food", "3.25")
            add_expense(file, "Food", "1.75")
            self.assertEqual(totals(file), {"Food": Decimal("5.00")})
            with self.assertRaises(ValueError):
                add_expense(file, "Food", "-1")

    def test_text_stats(self):
        self.assertEqual(analyze("Hello hello world!")["words"], 3)
        self.assertEqual(analyze("Hello hello world!")["unique_words"], 2)

    def test_password_hash(self):
        hashed = hash_password("correct horse")
        self.assertTrue(verify_password("correct horse", hashed))
        self.assertFalse(verify_password("wrong", hashed))
        self.assertNotEqual(hash_password("correct horse"), hashed)

    def test_signed_tokens(self):
        key = secrets.token_bytes(32)
        token = issue_token("alice", key, ttl_seconds=60, now=1000)
        self.assertEqual(validate_token(token, key, now=1059), "alice")
        self.assertIsNone(validate_token(token, key, now=1060))
        self.assertIsNone(validate_token(token, secrets.token_bytes(32), now=1001))
        self.assertIsNone(validate_token(token + "x", key, now=1001))


if __name__ == "__main__":
    unittest.main()
