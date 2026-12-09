import os
import pandas as pd
import pytest
import snowflake.connector
from dotenv import load_dotenv

load_dotenv()
CSV_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "sample.csv")


@pytest.fixture(scope="session")
def conn():
    c = snowflake.connector.connect(
        account=os.getenv("SF_ACCOUNT"),
        user=os.getenv("SF_USER"),
        password=os.getenv("SF_PASSWORD"),
        warehouse=os.getenv("SF_WAREHOUSE", "COMPUTE_WH"),
        database="ETL_TEST_DB",
    )
    yield c
    c.close()


@pytest.fixture(scope="session")
def source_df():
    # The CSV is the source of truth
    return pd.read_csv(CSV_PATH)


@pytest.fixture(scope="session")
def target_df(conn):
    cur = conn.cursor()
    cur.execute("SELECT * FROM TARGET.CUSTOMERS")
    df = pd.DataFrame(cur.fetchall(), columns=[c[0].lower() for c in cur.description])
    df["order_amount"] = df["order_amount"].astype(float)
    df["customer_id"] = df["customer_id"].astype(int)
    return df


@pytest.fixture(scope="session")
def expected_df(source_df):
    # Apply the mapping rules to the CSV = what the target SHOULD contain
    df = source_df.drop_duplicates().copy()
    df["full_name"] = df["first_name"].str.title() + " " + df["last_name"].str.title()
    df["email"] = df["email"].str.lower()
    df["country"] = df["country"].str.upper()
    return df[["customer_id", "full_name", "email", "order_amount", "country"]]
