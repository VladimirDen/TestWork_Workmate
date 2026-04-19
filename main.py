# -*- coding: utf-8 -*-
import argparse
import sys
import logging
from reports import REPORTS
from services.csv_reader import read_csv_files
from tabulate import tabulate

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s: %(message)s"
    )

def save_to_file(filename, data):
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(data)
        logging.info(f"Report saved to {filename}")
    except Exception as e:
        logging.error(f"Failed to save report to {filename}: {e}")
        sys.exit(1)

def main():
    setup_logging()

    parser = argparse.ArgumentParser()
    parser.add_argument("--files", nargs="+", required=True, help="Paths to CSV files")
    parser.add_argument("--report", required=True, help="Type of report")
    parser.add_argument("--output", help="Output file path for saving the report (optional)")

    args = parser.parse_args()

    report_class = REPORTS.get(args.report)

    if not report_class:
        logging.error(f"Unknown report '{args.report}'")
        logging.info(f"Available reports: {', '.join(REPORTS.keys())}")
        sys.exit(1)

    data = read_csv_files(args.files)

    report = report_class()
    result = report.generate(data)

    if not result:
        logging.info("No data matched the report criteria")
        sys.exit(0)
   
    table = tabulate(result, headers = "keys")       # Формирование результата в табличном виде

    if args.output:    # Если указан аргумент --output, сохраняем отчет в файл
        save_to_file(args.output, table)
    else:
        print(table)

if __name__ == "__main__":
    main()
