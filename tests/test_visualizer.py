
import pandas as pd
import pytest
import matplotlib.pyplot as plt

from src.visualizer import (
    plot_histogram,
    plot_bar_chart,
    plot_correlation_heatmap
)


@pytest.fixture
def sample_df():
    return pd.DataFrame({
        "price": [100, 200, 300, 400],
        "quantity": [1, 2, 2, 3],
        "category": ["A", "B", "A", "C"]
    })


def test_histogram(sample_df):
    fig = plot_histogram(sample_df, "price")
    assert fig is not None
    plt.close(fig)


def test_bar_chart(sample_df):
    fig = plot_bar_chart(sample_df, "category")
    assert fig is not None
    plt.close(fig)


def test_correlation_heatmap(sample_df):
    fig = plot_correlation_heatmap(sample_df)
    assert fig is not None
    plt.close(fig)


def test_missing_column(sample_df):
    with pytest.raises(ValueError):
        plot_histogram(sample_df, "unknown")


def test_non_numeric_histogram(sample_df):
    with pytest.raises(TypeError):
        plot_histogram(sample_df, "category")


def test_invalid_bins(sample_df):
    with pytest.raises(ValueError):
        plot_histogram(sample_df, "price", bins=0)


def test_invalid_top_n(sample_df):
    with pytest.raises(ValueError):
        plot_bar_chart(sample_df, "category", top_n=0)


def test_insufficient_numeric_columns():
    df = pd.DataFrame({"price": [100, 200, 300]})

    with pytest.raises(ValueError):
        plot_correlation_heatmap(df)
