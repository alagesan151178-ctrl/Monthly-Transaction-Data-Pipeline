
import pandas as pd


def clean_transactions(df):
    cleaned_df = df.copy()

    # Remove extra spaces from text columns
    for column in cleaned_df.select_dtypes(include="object").columns:
        cleaned_df[column] = cleaned_df[column].str.strip()

    # Convert date format
    if "date" in cleaned_df.columns:
        cleaned_df["date"] = pd.to_datetime(
            cleaned_df["date"],
            errors="coerce"
        )

    # Convert quantity and price
    for column in ["quantity", "price"]:
        if column in cleaned_df.columns:
            cleaned_df[column] = pd.to_numeric(
                cleaned_df[column],
                errors="coerce"
            )

    return cleaned_df


if __name__ == "__main__":
    print("HarvestIQ cleaning module ready!")
    
