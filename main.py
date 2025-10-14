import argparse
import os
import csv
from reports.builder import AverageRatingReportBuilder
from tabulate import tabulate
from reports.dto import ProductDTO


REPORTS = {
    "average-rating": AverageRatingReportBuilder,
}

parser = argparse.ArgumentParser()
parser.add_argument(
    "-f",
    "--files",
    dest="files",
    nargs="+",
    help="File with data",
    type=str,
    required=True,
)
parser.add_argument(
    "-r",
    "--report",
    dest="report",
    help="Report name",
    type=str,
    choices=REPORTS.keys(),
    required=True,
)


def run_cli():
    args = parser.parse_args()
    dto_data = []
    for file in args.files:
        if ".csv" not in file:
            print(f"File {file} is not a csv file")
            continue

        if not os.path.exists(file):
            print(f"File {file} does not exist")
            continue

        with open(file, "r", encoding="utf-8") as f:
            data = csv.DictReader(f)
            dto_data.extend([ProductDTO.from_dict(row) for row in data])

    report = REPORTS[args.report](args.report)
    report.add_data(dto_data)
    print(tabulate(report.generate_report(), headers="keys", tablefmt="grid"))


if __name__ == "__main__":
    run_cli()
