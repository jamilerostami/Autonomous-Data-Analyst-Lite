
import pandas as pd


def clean_data(
    df,
    remove_duplicates=False,
    missing_strategy="none"
):
    """
    Clean a DataFrame based on user-selected options.

    Parameters
    ----------
    df : pandas.DataFrame
        Input dataset.
    remove_duplicates : bool
        Whether to remove duplicate rows.
    missing_strategy : str
        Strategy for handling missing values:
        'none', 'mean', 'median', or 'drop'.

    Returns
    -------
    pandas.DataFrame
        A cleaned copy of the input DataFrame.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    valid_strategies = {"none", "mean", "median", "drop"}

    if missing_strategy not in valid_strategies:
        raise ValueError(
            f"Invalid missing strategy: {missing_strategy}"
        )

    cleaned_df = df.copy()

    if remove_duplicates:
        cleaned_df = cleaned_df.drop_duplicates()

    if missing_strategy == "mean":
        numeric_columns = cleaned_df.select_dtypes(
            include="number"
        ).columns

        cleaned_df[numeric_columns] = (
            cleaned_df[numeric_columns].fillna(
                cleaned_df[numeric_columns].mean()
            )
        )

    elif missing_strategy == "median":
        numeric_columns = cleaned_df.select_dtypes(
            include="number"
        ).columns

        cleaned_df[numeric_columns] = (
            cleaned_df[numeric_columns].fillna(
                cleaned_df[numeric_columns].median()
            )
        )

    elif missing_strategy == "drop":
        cleaned_df = cleaned_df.dropna()

    return cleaned_df
