
import pandas as pd
import pytest

from src.data_cleaner import clean_data


@pytest.fixture
def sample_df():
    return pd.DataFrame({
        "customer": ["Ali", "Sara", "Reza", "Sara", "Mina"],
        "age": [25, 30, None, 30, 40],
        "purchase": [100, 200, 150, 200, None]
    })


def test_mean_imputation(sample_df):
    result = clean_data(
        sample_df,
        missing_strategy="mean"
    )

    assert result["age"].isnull().sum() == 0
    assert result["purchase"].isnull().sum() == 0
    assert result.loc[2, "age"] == 31.25
    assert result.loc[4, "purchase"] == 162.5


def test_median_imputation(sample_df):
    result = clean_data(
        sample_df,
        missing_strategy="median"
    )

    assert result.loc[2, "age"] == 30
    assert result.loc[4, "purchase"] == 175


def test_drop_missing_values(sample_df):
    result = clean_data(
        sample_df,
        missing_strategy="drop"
    )

    assert len(result) == 3
    assert result.isnull().sum().sum() == 0


def test_remove_duplicates(sample_df):
    result = clean_data(
        sample_df,
        remove_duplicates=True
    )

    assert len(result) == 4
    assert result.duplicated().sum() == 0


def test_original_data_unchanged(sample_df):
    original = sample_df.copy()

    clean_data(
        sample_df,
        remove_duplicates=True,
        missing_strategy="mean"
    )

    pd.testing.assert_frame_equal(sample_df, original)


def test_no_cleaning(sample_df):
    result = clean_data(sample_df)

    pd.testing.assert_frame_equal(result, sample_df)


def test_invalid_strategy(sample_df):
    with pytest.raises(ValueError):
        clean_data(
            sample_df,
            missing_strategy="invalid"
        )


def test_invalid_input():
    with pytest.raises(TypeError):
        clean_data([1, 2, 3])
