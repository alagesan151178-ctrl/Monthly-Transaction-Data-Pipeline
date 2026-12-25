import pandas as pd


def match_members(transactions, members):
    """
    Match transactions using member code first.
    If code is missing, use mobile number.
    Never match using name alone.
    """

    df = transactions.copy()
    member_data = members.copy()

    df["member_match_status"] = "Exception"

    # Match using member code
    if "member_code" in df.columns and "member_code" in member_data.columns:

        code_map = member_data.drop_duplicates(
            "member_code"
        ).set_index("member_code")["member_code"]

        matched = df["member_code"].map(code_map).notna()
        df.loc[matched, "member_match_status"] = "Matched by code"

    # Match using mobile number if code is unavailable
    if "mobile" in df.columns and "mobile" in member_data.columns:

        mobile_map = member_data.drop_duplicates(
            "mobile"
        ).set_index("mobile")["mobile"]

        missing_code = df["member_code"].isna()
        mobile_match = df["mobile"].map(mobile_map).notna()

        df.loc[
            missing_code & mobile_match,
            "member_match_status"
        ] = "Matched by mobile"

    return df


if __name__ == "__main__":
    print("HarvestIQ member matching module ready!")
  
