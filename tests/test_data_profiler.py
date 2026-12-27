import pandas as pd
import pytest

from src.data_profiler import profile_data


def test_dataset_shape():
    df = pd.DataFrame({
        "name": ["Ali", "Sara"],
        "age": [25, 30]
    })

    profile = profile_data(df)

    assert profile["shape"]["rows"] == 2
    assert profile["shape"]["columns"] == 2


def test_column_types():
    df = pd.DataFrame({
        "age": [25, 30, 35],
        "city": ["Berlin", "Hamburg", "Munich"]
    })

    profile = profile_data(df)

    assert profile["numeric_columns"] == ["age"]
    assert profile["categorical_columns"] == ["city"]


def test_missing_values():
    df = pd.DataFrame({
        "age": [25, None, 35],
        "city": ["Berlin", None, "Munich"]
    })

    profile = profile_data(df)

    assert profile["missing_cells"] == 2


def test_duplicate_rows():
    df = pd.DataFrame({
        "name": ["Ali", "Sara", "Ali"],
        "age": [25, 30, 25]
    })

    profile = profile_data(df)

    assert profile["duplicate_rows"] == 1


def test_invalid_input():
    with pytest.raises(TypeError):
        profile_data("invalid input")
