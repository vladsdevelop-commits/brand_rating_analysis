import pytest
from src.reports import AverageRatingReport, ReportRegistry, report_registry
from src.models import Product


@pytest.fixture
def sample_products():
    return [
        Product("iphone 15 pro", "apple", 999, 4.9),
        Product("iphone 14", "apple", 799, 4.7),
        Product("galaxy s23", "samsung", 899, 4.8),
        Product("galaxy s22", "samsung", 699, 4.6),
        Product("redmi note 12", "xiaomi", 199, 4.6),
    ]


def test_average_rating_report(sample_products):
    report = AverageRatingReport()
    result = report.generate(sample_products)

    # Check structure
    assert len(result) == 3  # apple, samsung, xiaomi
    assert all('brand' in item for item in result)
    assert all('average_rating' in item for item in result)

    # Check calculations
    apple_data = next(item for item in result if item['brand'] == 'apple')
    samsung_data = next(item for item in result if item['brand'] == 'samsung')
    xiaomi_data = next(item for item in result if item['brand'] == 'xiaomi')

    assert apple_data['average_rating'] == 4.8  # (4.9 + 4.7) / 2
    assert samsung_data['average_rating'] == 4.7  # (4.8 + 4.6) / 2
    assert xiaomi_data['average_rating'] == 4.6

    # Check sorting (descending by rating)
    assert result[0]['average_rating'] >= result[1]['average_rating']
    assert result[1]['average_rating'] >= result[2]['average_rating']


def test_average_rating_report_empty():
    report = AverageRatingReport()
    result = report.generate([])
    assert result == []


def test_report_registry():
    registry = ReportRegistry()
    registry.register('test-report', AverageRatingReport)

    # Test getting report
    report = registry.get_report('test-report')
    assert isinstance(report, AverageRatingReport)

    # Test listing reports
    assert 'test-report' in registry.list_reports()

    # Test unknown report
    with pytest.raises(ValueError):
        registry.get_report('unknown-report')


def test_global_report_registry():
    assert 'average-rating' in report_registry.list_reports()
    report = report_registry.get_report('average-rating')
    assert isinstance(report, AverageRatingReport)
