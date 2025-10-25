import pytest
import tempfile
import os
from src.file_reader import read_csv_files, validate_files
from src.models import Product


@pytest.fixture
def sample_csv_file():
    content = """name,brand,price,rating
iphone 15 pro,apple,999,4.9
galaxy s23 ultra,samsung,1199,4.8
redmi note 12,xiaomi,199,4.6"""

    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        f.write(content)
        f.flush()
        yield f.name
    os.unlink(f.name)


@pytest.fixture
def sample_csv_file_2():
    content = """name,brand,price,rating
pixel 8,google,799,4.7
thinkpad x1,lenovo,1299,4.5"""

    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        f.write(content)
        f.flush()
        yield f.name
    os.unlink(f.name)


def test_read_csv_files(sample_csv_file):
    products = list(read_csv_files([sample_csv_file]))

    assert len(products) == 3
    assert isinstance(products[0], Product)
    assert products[0].name == "iphone 15 pro"
    assert products[0].brand == "apple"
    assert products[0].price == 999.0
    assert products[0].rating == 4.9


def test_read_multiple_csv_files(sample_csv_file, sample_csv_file_2):
    products = list(read_csv_files([sample_csv_file, sample_csv_file_2]))

    assert len(products) == 5
    brands = [p.brand for p in products]
    assert 'apple' in brands
    assert 'google' in brands


def test_validate_files_existing(sample_csv_file):
    # Should not raise an exception
    validate_files([sample_csv_file])


def test_validate_files_nonexistent():
    with pytest.raises(FileNotFoundError):
        validate_files(['nonexistent_file.csv'])
