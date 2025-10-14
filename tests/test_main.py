import os
import tempfile
import csv
import pytest
from unittest import mock
from main import run_cli


@pytest.fixture
def sample_csv_file():
    data = [
        {"name": "product1", "brand": "brand1", "rating": "5", "price": "300"},
        {"name": "product2", "brand": "brand2", "rating": "4", "price": "100"},
        {"name": "product3", "brand": "brand3", "rating": "3", "price": "200"},
    ]
    tmp_file = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".csv",
        mode="w",
        newline="",
        encoding="utf-8",
    )
    writer = csv.DictWriter(
        tmp_file,
        fieldnames=["name", "brand", "rating", "price"],
    )
    writer.writeheader()
    writer.writerows(data)
    tmp_file.close()
    yield tmp_file.name
    os.remove(tmp_file.name)


def test_cli_valid_file(sample_csv_file, capsys):
    test_args = [
        "main.py",
        "-f", sample_csv_file,
        "-r", "average-rating"
    ]

    with mock.patch("sys.argv", test_args):
        run_cli()

    captured = capsys.readouterr()
    assert "brand" in captured.out
    assert "brand1" in captured.out
    assert "5" in captured.out or "5.0" in captured.out


def test_cli_nonexistent_file(capsys):
    test_args = [
        "main.py",
        "-f", "nonexistent.csv",
        "-r", "average-rating"
    ]

    with mock.patch("sys.argv", test_args):
        run_cli()

    captured = capsys.readouterr()
    assert "does not exist" in captured.out


def test_cli_wrong_extension(tmp_path, capsys):
    wrong_file = tmp_path / "data.txt"
    wrong_file.write_text("some text")

    test_args = [
        "main.py",
        "--files", str(wrong_file),
        "--report", "average-rating"
    ]

    with mock.patch("sys.argv", test_args):
        run_cli()

    captured = capsys.readouterr()
    assert "is not a csv file" in captured.out


def test_cli_empty_csv(tmp_path, capsys):
    empty_file = tmp_path / "empty.csv"
    empty_file.write_text("name,brand,rating,price\n")

    test_args = [
        "main.py",
        "-f", str(empty_file),
        "-r", "average-rating"
    ]

    with mock.patch("sys.argv", test_args):
        run_cli()

    captured = capsys.readouterr()
    assert "brand" not in captured.out or "rating" not in captured.out
