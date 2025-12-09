import argparse
from tabulate import tabulate

from reader import read_csv_files
from reports.performance import PerformanceReport


AVAILABLE_REPORTS = {
    "performance": PerformanceReport,
}


def parse_args():
    parser = argparse.ArgumentParser(description="Report generator")
    parser.add_argument("--files", nargs="+", required=True,
                        help="CSV files with completed tasks")
    parser.add_argument("--report", required=True,
                        choices=AVAILABLE_REPORTS.keys(),
                        help="Name of the report")

    return parser.parse_args()


def main():
    args = parse_args()
    rows = read_csv_files(args.files)

    report_class = AVAILABLE_REPORTS[args.report]
    report = report_class()

    table = report.generate(rows)

    print(tabulate(table, headers="keys", tablefmt="github"))


if __name__ == "__main__":
    main()
