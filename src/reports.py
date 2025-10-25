from typing import List, Dict, Any, Callable
from collections import defaultdict
from .models import Product


class ReportGenerator:
    """Base class for report generators."""

    def generate(self, products: List[Product]) -> List[Dict[str, Any]]:
        raise NotImplementedError("Subclasses must implement generate method")


class AverageRatingReport(ReportGenerator):
    """Generate average rating report by brand."""

    def generate(self, products: List[Product]) -> List[Dict[str, Any]]:
        brand_ratings = defaultdict(list)

        for product in products:
            brand_ratings[product.brand].append(product.rating)

        report_data = []
        for brand, ratings in brand_ratings.items():
            avg_rating = sum(ratings) / len(ratings)
            report_data.append({
                'brand': brand,
                'average_rating': round(avg_rating, 2)
            })

        # Sort by average rating descending
        report_data.sort(key=lambda x: x['average_rating'], reverse=True)
        return report_data


class ReportRegistry:
    """Registry for available reports."""

    def __init__(self):
        self._reports: Dict[str, Callable[[], ReportGenerator]] = {}

    def register(self, name: str, report_factory: Callable[[], ReportGenerator]) -> None:
        self._reports[name] = report_factory

    def get_report(self, name: str) -> ReportGenerator:
        if name not in self._reports:
            raise ValueError(
                f"Unknown report: {name}. Available reports: {list(self._reports.keys())}")
        return self._reports[name]()

    def list_reports(self) -> List[str]:
        return list(self._reports.keys())


# Global report registry
report_registry = ReportRegistry()
report_registry.register('average-rating', AverageRatingReport)
