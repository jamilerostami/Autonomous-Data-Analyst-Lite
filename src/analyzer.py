
import re
import pandas as pd


def _is_identifier_column(column_name):
    """Check whether a column name represents an identifier."""

    name = str(column_name).strip().lower()

    # Separate camelCase names such as customerID
    name = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", str(column_name))
    name = name.lower().strip()

    tokens = re.split(r"[_\s\-]+", name)

    return (
        name == "id"
        or "identifier" in tokens
        or "id" in tokens
        or name.endswith("_id")
    )


def _get_numeric_columns(df):
    """Return numeric columns excluding identifier columns."""

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns

    return [
        column
        for column in numeric_columns
        if not _is_identifier_column(column)
    ]


def get_numeric_summary(df):
    """Calculate descriptive statistics for numeric columns."""

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    numeric_columns = _get_numeric_columns(df)

    if not numeric_columns:
        return pd.DataFrame()

    numeric_df = df[numeric_columns]

    summary = numeric_df.describe().T

    summary = summary.rename(columns={
        "count": "count",
        "mean": "mean",
        "std": "std",
        "min": "min",
        "25%": "q1",
        "50%": "median",
        "75%": "q3",
        "max": "max"
    })

    return summary


def get_categorical_summary(df):
    """Calculate frequency statistics for categorical columns."""

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    categorical_df = df.select_dtypes(
        include=["object", "category", "string"]
    )

    results = []

    for column in categorical_df.columns:
        series = categorical_df[column].dropna()

        if series.empty:
            most_frequent = None
            frequency = 0
        else:
            counts = series.value_counts()
            most_frequent = counts.index[0]
            frequency = int(counts.iloc[0])

        results.append({
            "column": column,
            "count": int(series.count()),
            "unique_count": int(series.nunique()),
            "most_frequent": most_frequent,
            "frequency": frequency
        })

    return pd.DataFrame(results)


def get_correlation(df, method="pearson"):
    """Calculate correlation between numeric non-ID columns."""

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    valid_methods = {"pearson", "spearman", "kendall"}

    if method not in valid_methods:
        raise ValueError(
            f"Invalid correlation method: {method}"
        )

    numeric_columns = _get_numeric_columns(df)

    if not numeric_columns:
        return pd.DataFrame()

    numeric_df = df[numeric_columns]

    return numeric_df.corr(method=method)


def analyze_data(df, correlation_method="pearson"):
    """Run all statistical analyses on a dataset."""

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    results = {
        "numeric_summary": get_numeric_summary(df),
        "categorical_summary": get_categorical_summary(df),
        "correlation": get_correlation(
            df,
            method=correlation_method
        )
    }

    return results
