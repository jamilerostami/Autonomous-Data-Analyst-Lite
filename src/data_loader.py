
from pathlib import Path
import pandas as pd


def load_data(file_path):
    """
    Load a CSV or Excel file into a Pandas DataFrame.

    Supports common Persian and English CSV encodings.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the format is unsupported or the file is empty.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )

    extension = file_path.suffix.lower()

    if extension not in [".csv", ".xlsx", ".xls"]:
        raise ValueError(
            f"Unsupported file format: {extension}"
        )

    if file_path.stat().st_size == 0:
        raise ValueError("The uploaded file is empty.")

    try:
        if extension == ".csv":
            encodings = ["utf-8-sig", "utf-8", "cp1256"]

            for encoding in encodings:
                try:
                    df = pd.read_csv(
                        file_path,
                        encoding=encoding
                    )
                    break

                except UnicodeDecodeError:
                    continue

            else:
                raise ValueError(
                    "Unable to decode the CSV file. "
                    "Please save it using UTF-8 encoding."
                )

        else:
            df = pd.read_excel(file_path)

    except pd.errors.EmptyDataError:
        raise ValueError("The CSV file contains no data.")

    if df.empty:
        raise ValueError("The uploaded file contains no data.")

    return df
