"""Audit CSV files against a small, explicit data contract.

Uses only the Python standard library and streams rows through csv.DictReader.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any


def audit_csv(
    path: str | Path,
    required_columns: tuple[str, ...] = (),
    unique_columns: tuple[str, ...] = (),
) -> dict[str, Any]:
    """Return a deterministic audit report for a CSV file.

    A row is considered a duplicate when the tuple of values in unique_columns
    has already appeared. Empty unique keys are ignored.
    """
    source = Path(path)
    if not source.is_file():
        raise FileNotFoundError(f"CSV file not found: {source}")

    with source.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        headers = reader.fieldnames or []
        if len(headers) != len(set(headers)):
            raise ValueError("CSV contains duplicate column names")

        missing_columns = sorted(set(required_columns) - set(headers))
        unknown_unique = sorted(set(unique_columns) - set(headers))
        if unknown_unique:
            raise ValueError(f"Unique columns not found: {', '.join(unknown_unique)}")

        null_counts: Counter[str] = Counter()
        seen: set[tuple[str, ...]] = set()
        duplicate_rows: list[int] = []
        row_count = 0

        for row_number, row in enumerate(reader, start=2):
            row_count += 1
            for column in headers:
                if row.get(column) is None or not row[column].strip():
                    null_counts[column] += 1

            if unique_columns and not missing_columns:
                key = tuple((row.get(column) or "").strip() for column in unique_columns)
                if any(key):
                    if key in seen:
                        duplicate_rows.append(row_number)
                    else:
                        seen.add(key)

    return {
        "file": source.name,
        "row_count": row_count,
        "columns": headers,
        "missing_required_columns": missing_columns,
        "empty_values": {name: null_counts[name] for name in headers if null_counts[name]},
        "duplicate_key_rows": duplicate_rows,
        "passed": not missing_columns and not null_counts and not duplicate_rows,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit a CSV against required and unique columns.")
    parser.add_argument("file", help="Path to the CSV file")
    parser.add_argument("--required", default="", help="Comma-separated required column names")
    parser.add_argument("--unique", default="", help="Comma-separated columns forming a unique key")
    args = parser.parse_args(argv)

    required = tuple(item.strip() for item in args.required.split(",") if item.strip())
    unique = tuple(item.strip() for item in args.unique.split(",") if item.strip())
    try:
        report = audit_csv(args.file, required, unique)
    except (OSError, ValueError, csv.Error) as error:
        print(f"csv-contract-audit: {error}", file=sys.stderr)
        return 2

    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
