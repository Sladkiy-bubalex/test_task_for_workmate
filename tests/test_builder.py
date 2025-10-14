import pytest
import sys
import os


sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), "..")),
)


from reports.builder import AverageRatingReportBuilder  # noqa
from reports.dto import ProductDTO  # noqa


@pytest.fixture
def test_data():
    return [
        ProductDTO("product1", "brand1", 5, 300),
        ProductDTO("product2", "brand2", 4, 100),
        ProductDTO("product3", "brand3", 3, 200),
    ]


def test_generate_rating_report(test_data):
    builder = AverageRatingReportBuilder("average-rating")
    builder.add_data(test_data)
    report = builder.generate_report()

    assert len(report) == 3
    assert any(r["brand"] == "brand1" for r in report)
    assert any(r["rating"] == 5 for r in report)


@pytest.mark.parametrize(
    "data,expected_length,expected_result",
    [
        (
            [
                ProductDTO("product1", "brand1", 5, 300),
                ProductDTO("product2", "brand2", 4, 100),
                ProductDTO("product3", "brand3", 3, 200),
            ],
            3,
            [
                {"brand": "brand1", "rating": 5.0},
                {"brand": "brand2", "rating": 4.0},
                {"brand": "brand3", "rating": 3.0},
            ]
        ),
        (
            [
                ProductDTO("product1", "brand1", 5, 300),
                ProductDTO("product2", "brand1", 4, 100),
                ProductDTO("product3", "brand1", 3, 200),
            ],
            1,
            [
                {"brand": "brand1", "rating": 4.0},
            ]
        ),
        (
            [],
            0,
            []
        )
    ]
)
def test_generate_report_parametrized(data, expected_length, expected_result):
    builder = AverageRatingReportBuilder("average-rating")
    builder.add_data(data)
    report = builder.generate_report()

    assert len(report) == expected_length

    for expected in expected_result:
        assert any(
            (
                r["brand"] == expected["brand"] and
                r["rating"] == expected["rating"]
            )
            for r in report
        )

    if len(report) > 1:
        ratings = [item["rating"] for item in report]
        assert ratings == sorted(ratings, reverse=True)
