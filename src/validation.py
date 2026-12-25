import pandas as pd


def validate_transactions(df):
    """
    Validate HarvestIQ transaction data.
    """

    errors = []

    # Check required columns
    required_columns = [
        "date",
        "crop",
        "quantity",
        "price"
    ]

    for column in required_columns:
        if column not in df.columns:
            errors.append(f"Missing column: {column}")

    if errors:
        return errors

    # Check missing values
    for column in required_columns:
        if df[column].isnull().any():
            errors.append(f"Missing values found in {column}")

    # Check invalid quantity
    if (df["quantity"] <= 0).any():
        errors.append("Invalid quantity found")

    # Check invalid price
    if (df["price"] <= 0).any():
        errors.append("Invalid price found")

    return errors


if __name__ == "__main__":
    print("HarvestIQ validation module ready!")
  
