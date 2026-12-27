
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import arabic_reshaper

from bidi.algorithm import get_display


# --------------------------------------------------
# Persian Text Support
# --------------------------------------------------

def format_persian(text):
    """
    Format Persian and Arabic text for correct
    display in Matplotlib.
    """

    text = str(text)

    reshaped_text = arabic_reshaper.reshape(text)

    return get_display(reshaped_text)


# Set a font that supports Persian characters
plt.rcParams["font.family"] = "Tahoma"
plt.rcParams["axes.unicode_minus"] = False


# --------------------------------------------------
# Histogram
# --------------------------------------------------

def plot_histogram(df, column, bins=10):
    """
    Plot a histogram for a numeric column.
    Supports Persian column names.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if column not in df.columns:
        raise ValueError(f"Column '{column}' does not exist.")

    if not pd.api.types.is_numeric_dtype(df[column]):
        raise TypeError(f"Column '{column}' must be numeric.")

    if bins <= 0:
        raise ValueError("Bins must be greater than zero.")

    plt.figure(figsize=(8, 5))

    sns.histplot(
        data=df,
        x=column,
        bins=bins,
        kde=True
    )

    plt.title(format_persian(f"Distribution of {column}"))
    plt.xlabel(format_persian(column))
    plt.ylabel(format_persian("Frequency"))

    plt.tight_layout()

    return plt.gcf()


# --------------------------------------------------
# Bar Chart
# --------------------------------------------------

def plot_bar_chart(df, column, top_n=10):
    """
    Plot a bar chart for a categorical column.
    Supports Persian categories and labels.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if column not in df.columns:
        raise ValueError(f"Column '{column}' does not exist.")

    if top_n <= 0:
        raise ValueError("top_n must be greater than zero.")

    counts = df[column].dropna().value_counts().head(top_n)

    if counts.empty:
        raise ValueError("Column contains no valid values.")

    plt.figure(figsize=(8, 5))

    sns.barplot(
        x=[format_persian(value) for value in counts.index],
        y=counts.values
    )

    plt.title(format_persian(f"Top Categories in {column}"))
    plt.xlabel(format_persian(column))
    plt.ylabel(format_persian("Frequency"))

    plt.xticks(rotation=45)
    plt.tight_layout()

    return plt.gcf()


# --------------------------------------------------
# Correlation Heatmap
# --------------------------------------------------

def plot_correlation_heatmap(df):
    """
    Plot a heatmap of correlations between numeric columns.
    Supports Persian column names.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    numeric_df = df.select_dtypes(include="number")

    if numeric_df.shape[1] < 2:
        raise ValueError(
            "At least two numeric columns are required."
        )

    correlation = numeric_df.corr()

    correlation.index = [
        format_persian(column)
        for column in correlation.index
    ]

    correlation.columns = [
        format_persian(column)
        for column in correlation.columns
    ]

    plt.figure(figsize=(8, 6))

    sns.heatmap(
        correlation,
        annot=True,
        cmap="coolwarm",
        fmt=".2f",
        linewidths=0.5
    )

    plt.title(format_persian("Correlation Heatmap"))
    plt.tight_layout()

    return plt.gcf()
