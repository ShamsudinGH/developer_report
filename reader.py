import csv
from pathlib import Path


def read_csv_files(file_paths):
    all_rows = []

    for path in file_paths:
        file_path = Path(path)
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        with file_path.open(encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                all_rows.append(row)

    return all_rows
