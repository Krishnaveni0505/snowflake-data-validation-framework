import pandas as pd


def test_row_count(expected_df, target_df):
    assert len(expected_df) == len(target_df)


def test_no_duplicate_ids(target_df):
    assert target_df["customer_id"].is_unique


def test_amount_total(expected_df, target_df):
    assert round(expected_df["order_amount"].sum(), 2) == round(target_df["order_amount"].sum(), 2)


def test_country_uppercase(target_df):
    assert (target_df["country"] == target_df["country"].str.upper()).all()


def test_email_lowercase(target_df):
    emails = target_df["email"].dropna()
    assert (emails == emails.str.lower()).all()


def test_null_email_count(expected_df, target_df):
    assert expected_df["email"].isna().sum() == target_df["email"].isna().sum()


def test_full_data_match(expected_df, target_df):
    exp = expected_df.sort_values("customer_id").reset_index(drop=True)
    tgt = target_df.sort_values("customer_id").reset_index(drop=True)
    pd.testing.assert_frame_equal(exp, tgt, check_dtype=False)
