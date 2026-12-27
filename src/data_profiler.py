import pandas as pd
from pandas.api.types import (
    is_numeric_dtype,
    is_datetime64_any_dtype,
    is_bool_dtype
)


def profile_data(df):
    """
    Analyze the structure and quality of a Pandas DataFrame.

    Returns:
        dict: Dataset summary and column-level statistics.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    rows, columns = df.shape

    numeric_columns = []
    categorical_columns = []
    datetime_columns = []
    column_profiles = []

    for position in range(columns):
        series = df.iloc[:, position]
        column_name = df.columns[position]

        if is_datetime64_any_dtype(series):
            column_type = "datetime"
            datetime_columns.append(column_name)

        elif is_numeric_dtype(series) and not is_bool_dtype(series):
            column_type = "numeric"
            numeric_columns.append(column_name)

        else:
            column_type = "categorical"
            categorical_columns.append(column_name)

        missing_count = int(series.isna().sum())

        missing_percentage = (
            (missing_count / rows) * 100 if rows > 0 else 0
        )

        column_profiles.append({
            "column": str(column_name),
            "position": position,
            "dtype": str(series.dtype),
            "inferred_type": column_type,
            "missing_count": missing_count,
            "missing_percentage": round(missing_percentage, 2),
            "unique_count": int(series.nunique(dropna=True)),
            "sample_values": (
                series.dropna().astype(str).unique()[:3].tolist()
            )
        })

    result = {
        "shape": {
            "rows": rows,
            "columns": columns
        },
        "column_names": [str(col) for col in df.columns],
        "numeric_columns": [str(col) for col in numeric_columns],
        "categorical_columns": [str(col) for col in categorical_columns],
        "datetime_columns": [str(col) for col in datetime_columns],
        "missing_cells": int(df.isna().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "memory_usage_mb": round(
            df.memory_usage(deep=True).sum() / (1024 ** 2), 4
        ),
        "column_profiles": column_profiles
    }

    return result
