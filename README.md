
# Monthly Transaction Data Pipeline

## Project Overview
A Python-based data loading and validation project developed as part of the LogicVeda Data Science and Analytics Internship.

## Objectives
- Load 12 monthly transaction CSV files.
- Preserve original raw files.
- Validate monthly row counts.
- Maintain a transaction loading log.
- Verify file integrity using SHA-256 checksums.

## Technologies Used
- Python
- Pandas
- SQLite
- CSV
- SHA-256

## Project Structure
```text
Monthly-Transaction-Data-Pipeline/
├── main.py
├── requirements.txt
├── README.md
├── data/
├── raw/
└── load_log.csv
```

## Installation
Install dependencies:

```bash
pip install -r requirements.txt
```

## Execution
Place all 12 monthly CSV files inside the data folder.

Run:

```bash
python main.py
```

## Validation
The program checks:
- Number of files processed.
- Original and loaded row counts.
- Monthly reconciliation differences.
- SHA-256 checksum matching.

## Output
- SQLite database: transactions.db
- Loading report: load_log.csv
- Original file copies: raw/

## Status
Implementation and validation depend on the actual 12 monthly transaction files.

