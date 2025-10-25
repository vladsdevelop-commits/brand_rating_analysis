import pytest
import tempfile
import os
from unittest.mock import patch, MagicMock
from src.cli import parse_arguments, main


@pytest.fixture
def sample_csv_file():
    content = """name,brand,price,rating
iphone 15 pro,apple,999,4.9
galaxy s23 ultra,samsung,1199,4.8"""

    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        f.write(content)
        f.flush()
        yield f.name
    os.unlink(f.name)


def test_parse_arguments():
    test_args = [
        '--files', 'file1.csv', 'file2.csv',
        '--report', 'average-rating'
    ]

    with patch('sys.argv', ['script_name'] + test_args):
        args = parse_arguments()

        assert args.files == ['file1.csv', 'file2.csv']
        assert args.report == 'average-rating'


def test_parse_arguments_missing_required():
    with patch('sys.argv', ['script_name']):
        with pytest.raises(SystemExit):
            parse_arguments()


@patch('src.cli.tabulate')
@patch('src.cli.report_registry')
@patch('src.cli.read_csv_files')
@patch('src.cli.validate_files')
def test_main_success(mock_validate, mock_read_files, mock_registry, mock_tabulate, sample_csv_file):
    # Mock dependencies
    mock_products = [
        MagicMock(brand='apple', rating=4.9),
        MagicMock(brand='samsung', rating=4.8),
    ]
    mock_read_files.return_value = mock_products

    mock_report = MagicMock()
    mock_report.generate.return_value = [
        {'brand': 'apple', 'average_rating': 4.9},
        {'brand': 'samsung', 'average_rating': 4.8},
    ]
    mock_registry.get_report.return_value = mock_report

    mock_tabulate.return_value = "formatted_table"

    # Test with sample file
    with patch('sys.argv', ['script_name', '--files', sample_csv_file, '--report', 'average-rating']):
        with patch('builtins.print') as mock_print:
            main()

            # Verify calls
            mock_validate.assert_called_once_with([sample_csv_file])
            mock_read_files.assert_called_once_with([sample_csv_file])
            mock_registry.get_report.assert_called_once_with('average-rating')
            mock_tabulate.assert_called_once()
            mock_print.assert_called()


@patch('src.cli.validate_files')
def test_main_file_not_found(mock_validate):
    mock_validate.side_effect = FileNotFoundError("File not found")

    with patch('sys.argv', ['script_name', '--files', 'nonexistent.csv', '--report', 'average-rating']):
        with patch('builtins.print') as mock_print:
            with pytest.raises(SystemExit):
                main()

            mock_print.assert_called_with("Error: File not found")
