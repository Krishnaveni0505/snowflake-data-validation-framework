def test_file_is_present(conn):
    cur = conn.cursor()
    cur.execute("LIST @ETL_TEST_DB.STAGING.CSV_STAGE")
    rows = cur.fetchall()
    assert len(rows) > 0, "No file found in the landing stage"