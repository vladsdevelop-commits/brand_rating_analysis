import csv
from typing import List, Iterator
from .models import Product


def read_csv_files(file_paths: List[str]) -> Iterator[Product]:
    """Read multiple CSV files and yield Product objects."""
    for file_path in file_paths:
        with open(file_path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                yield Product.from_dict(row)


def validate_files(file_paths: List[str]) -> None:
    """Validate that all files exist and are accessible."""
    for file_path in file_paths:
        try:
            with open(file_path, 'r', encoding='utf-8'):
                pass
        except FileNotFoundError:
            raise FileNotFoundError(f"File not found: {file_path}")
        except PermissionError:
            raise PermissionError(f"Permission denied: {file_path}")
        except Exception as e:
            raise Exception(f"Error reading file {file_path}: {str(e)}")
