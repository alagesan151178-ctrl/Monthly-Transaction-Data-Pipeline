import pandas as pd
from pathlib import Path


def load_company_file(file_path):
    """
    Load company transaction data without modifying
    the original source file.
    """

    file_path = Path(file_path)

    df = pd.read_csv(file_path)

    # Preserve original row number and source filename
    df.insert(0, "source_row_number", range(1, len(df) + 1))
    df.insert(0, "source_file", file_path.name)

    return df


if __name__ == "__main__":
    print("HarvestIQ ingestion module ready!")
