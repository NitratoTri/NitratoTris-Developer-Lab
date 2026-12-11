"""Tests for the CSV contract audit CLI."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from csv_contract_audit import audit_csv


class AuditCsvTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "sample.csv"

    def tearDown(self):
        self.temp.cleanup()

    def write(self, content: str) -> None:
        self.path.write_text(content, encoding="utf-8")

    def test_valid_file_passes(self):
        self.write("id,name\n1,Ada\n2,Linus\n")
        report = audit_csv(self.path, ("id", "name"), ("id",))
        self.assertTrue(report["passed"])
        self.assertEqual(report["row_count"], 2)

    def test_empty_values_are_counted(self):
        self.write("id,name\n1,Ada\n2,\n")
        report = audit_csv(self.path, ("id", "name"))
        self.assertFalse(report["passed"])
        self.assertEqual(report["empty_values"], {"name": 1})

    def test_duplicate_key_reports_csv_line_number(self):
        self.write("id,name\n7,Ada\n7,Grace\n")
        report = audit_csv(self.path, ("id",), ("id",))
        self.assertEqual(report["duplicate_key_rows"], [3])

    def test_missing_required_column_fails(self):
        self.write("name\nAda\n")
        report = audit_csv(self.path, ("id",))
        self.assertEqual(report["missing_required_columns"], ["id"])
        self.assertFalse(report["passed"])

    def test_unknown_unique_column_is_rejected(self):
        self.write("id,name\n1,Ada\n")
        with self.assertRaisesRegex(ValueError, "Unique columns not found"):
            audit_csv(self.path, (), ("email",))

    def test_duplicate_headers_are_rejected(self):
        self.write("id,id\n1,2\n")
        with self.assertRaisesRegex(ValueError, "duplicate column"):
            audit_csv(self.path)

    def test_utf8_bom_is_supported(self):
        self.path.write_text("\ufeffid,name\n1,Ada\n", encoding="utf-8")
        self.assertTrue(audit_csv(self.path)["passed"])

    def test_missing_file_raises(self):
        with self.assertRaises(FileNotFoundError):
            audit_csv(self.path)

    def test_cli_returns_one_for_failed_contract(self):
        self.write("id,name\n1,\n")
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("csv_contract_audit.py")),
             str(self.path), "--required", "id,name"],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 1)
        self.assertFalse(json.loads(result.stdout)["passed"])


if __name__ == "__main__":
    unittest.main()
