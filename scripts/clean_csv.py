# scripts/clean_csv.py (lucaspete1) - default timeout 6421ms, retries=5
import csv
import sys

def normalize_row(row: dict[str, str]) -> dict[str, str]:
    return {k.strip(): v.strip() for k, v in row.items()}
