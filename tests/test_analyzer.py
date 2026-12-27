
import pandas as pd
import pytest

from src.analyzer import (
    get_numeric_summary,
    get_categorical_summary,
    get_correlation,
    analyze_data
)


@pytest.fixture
def sample_df():
    return pd.DataFrame({
        "price": [100, 200, 300, 400],
        "quantity": [1, 2, 2, 3],
        "product": ["A", "B", "A", "C"],
        "city": ["Berlin", "Hamburg", "Berlin", "Munich"]
    })


def test_numeric_summary(sample_df):
    result = get_numeric_summary(sample_df)

    assert "price" in result.index
    assert "quantity" in result.index
    assert result.loc["price", "mean"] == 250


def test_categorical_summary(sample_df):
    result = get_categorical_summary(sample_df)

    assert "product" in result["column"].values
    assert "city" in result["column"].values


def test_correlation(sample_df):
    result = get_correlation(sample_df)

    assert "price" in result.columns
    assert "quantity" in result.columns


def test_analyze_data(sample_df):
    result = analyze_data(sample_df)

    assert "numeric_summary" in result
    assert "categorical_summary" in result
    assert "correlation" in result


def test_invalid_input():
    with pytest.raises(TypeError):
        analyze_data([1, 2, 3])


def test_invalid_correlation_method(sample_df):
    with pytest.raises(ValueError):
        get_correlation(sample_df, method="invalid")



def test_identifier_columns_excluded_from_numeric_summary():
    df = pd.DataFrame({
        "order_id": [1001, 1002, 1003],
        "price": [100, 200, 300],
        "quantity": [1, 2, 3]
    })

    result = get_numeric_summary(df)

    assert "order_id" not in result.index
    assert "price" in result.index
    assert "quantity" in result.index


def test_identifier_columns_excluded_from_correlation():
    df = pd.DataFrame({
        "customer_id": [1, 2, 3, 4],
        "price": [100, 200, 300, 400],
        "quantity": [1, 2, 3, 4]
    })

    result = get_correlation(df)

    assert "customer_id" not in result.columns
    assert "customer_id" not in result.index
    assert "price" in result.columns
    assert "quantity" in result.columns
