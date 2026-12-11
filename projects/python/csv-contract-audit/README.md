# CSV Contract Audit

A dependency-free Python CLI that checks a CSV file against a lightweight data contract. It is intended for small data-import workflows where malformed files should be rejected before reaching an application or database.

## Features

- Reads UTF-8 CSV files, including files with a UTF-8 BOM.
- Checks that required columns exist.
- Counts empty values per column.
- Detects duplicate composite keys and reports their CSV line numbers.
- Produces a machine-readable JSON report.
- Uses the Python standard library only and streams records instead of loading the entire file.

## Requirements

- Python 3.11 or newer.
- No third-party packages.

## Run

From this directory:

```bash
python csv_contract_audit.py data/customers.csv --required id,email --unique id
```

A successful audit exits with code `0`; a contract violation exits with code `1`; an unreadable or structurally invalid input exits with code `2`.

Example report:

```json
{
  "file": "customers.csv",
  "row_count": 2,
  "columns": ["id", "email"],
  "missing_required_columns": [],
  "empty_values": {},
  "duplicate_key_rows": [],
  "passed": true
}
```

## Run tests

```bash
python -m unittest -v
```

The tests cover valid input, missing columns, empty cells, duplicate keys, duplicate headers, UTF-8 BOM handling, missing files, and CLI exit codes.

## Limitations

This tool validates presence and uniqueness, not semantic types, foreign keys, or business rules. It does not modify the source file. Duplicate detection keeps the observed keys in memory, so memory usage grows with the number of unique keys when `--unique` is used.

## AI assistance

This contribution may have been prepared with AI assistance. It should be reviewed, run, and understood by the repository owner before being presented as independently authored work.
