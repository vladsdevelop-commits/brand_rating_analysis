import argparse
from typing import List
from tabulate import tabulate

from .file_reader import read_csv_files, validate_files
from .reports import report_registry


def parse_arguments():
    parser = argparse.ArgumentParser(
        description='Generate brand analysis reports')
    parser.add_argument(
        '--files',
        nargs='+',
        required=True,
        help='Paths to CSV files with product data'
    )
    parser.add_argument(
        '--report',
        required=True,
        help='Name of the report to generate'
    )
    return parser.parse_args()


def main():
    args = parse_arguments()

    try:
        # Validate files
        validate_files(args.files)

        # Read products from files
        products = list(read_csv_files(args.files))

        if not products:
            print("No data found in the provided files.")
            return

        # Generate report
        report_generator = report_registry.get_report(args.report)
        report_data = report_generator.generate(products)

        # Display report
        if report_data:
            headers = report_data[0].keys()
            rows = [list(item.values()) for item in report_data]
            print(tabulate(rows, headers=headers, tablefmt='grid'))
        else:
            print("No data available for the report.")

    except Exception as e:
        print(f"Error: {str(e)}")
        exit(1)


if __name__ == '__main__':
    main()
