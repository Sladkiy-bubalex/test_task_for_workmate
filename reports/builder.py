from abc import ABC, abstractmethod
from typing import List
from statistics import mean
from collections import defaultdict
from config import logger
from reports.dto import ProductDTO


class Report:
    """
    Report class
    """
    def __init__(self, name: str):
        self.name = name
        self.data = []

    def __repr__(self):
        return f"Report(name={self.name})"


class Builder(ABC):
    """
    Builder class
    """
    @abstractmethod
    def add_data(self, data) -> None:
        """
        Adding data to a report
        """
        pass

    @abstractmethod
    def build(self):
        """
        Build report
        """
        pass


class AverageRatingReportBuilder(Builder):
    """
    AverageRatingReportBuilder class
    """
    def __init__(self, name: str):
        self.report = Report(name)

    def add_data(self, data: List[ProductDTO]) -> None:
        self.report.data = data

    def build(self):
        return self

    def generate_report(self) -> List[dict]:
        if not self.report.data:
            return []

        result = defaultdict(lambda: {"rating": []})

        try:
            for item in self.report.data:
                if not item:
                    continue

                result[item.brand]["rating"].append(item.rating)
        except Exception as e:
            logger.error(f"Error while generating report: {e}")
            return []

        return sorted([
            {
                "brand": key,
                "rating": round(mean(value["rating"]), 2)
            }
            for key, value in result.items()
        ], key=lambda x: x["rating"], reverse=True)
