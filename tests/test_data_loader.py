import pandas as pd
import pytest

from src.data_loader import load_data


def test_load_csv(tmp_path):
    file_path = tmp_path / "sample.csv"

    pd.DataFrame({
        "name": ["Ali", "Sara"],
        "age": [25, 30]
    }).to_csv(file_path, index=False)

    df = load_data(file_path)

    assert df.shape == (2, 2)
    assert list(df.columns) == ["name", "age"]


def test_load_excel(tmp_path):
    file_path = tmp_path / "sample.xlsx"

    pd.DataFrame({
        "name": ["Ali", "Sara"],
        "age": [25, 30]
    }).to_excel(file_path, index=False)

    df = load_data(file_path)

    assert df.shape == (2, 2)


def test_missing_file(tmp_path):
    file_path = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        load_data(file_path)


def test_unsupported_format(tmp_path):
    file_path = tmp_path / "sample.txt"
    file_path.write_text("test")

    with pytest.raises(ValueError, match="Unsupported"):
        load_data(file_path)


def test_empty_file(tmp_path):
    file_path = tmp_path / "empty.csv"
    file_path.write_text("")

    with pytest.raises(ValueError, match="empty"):
        load_data(file_path)
