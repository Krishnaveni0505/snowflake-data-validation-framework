# Test Cases: Customer Load (CSV to Snowflake)

**Source:** data/sample.csv (11 data rows, 1 duplicate)

**Target:** ETL_TEST_DB.TARGET.CUSTOMERS

**Primary key:** customer_id

| TC ID | Scenario | Precondition / Test data | Steps | Expected result | Priority | Type | Source (STM / AC) |
|---|---|---|---|---|---|---|---|
| TC01 | Row count after removing duplicates | sample.csv loaded | Compare distinct source rows with target rows | Distinct source rows = target rows (10). Source has 11 rows, 1 duplicate (customer 5) | High | Automated | AC: no duplicate customers |
| TC02 | Schema validation | Target table exists | Compare target columns (name, order, data type, precision) with the STM using INFORMATION_SCHEMA.COLUMNS | 5 columns: CUSTOMER_ID, FULL_NAME, EMAIL, ORDER_AMOUNT (2 decimals), COUNTRY, as per STM | High | Automated | STM |
| TC03 | PK duplicate check | Target loaded | Group target by customer_id and count | No customer_id appears more than once | High | Automated | AC: no duplicate customers |
| TC04 | PK null check | Target loaded | Count rows where customer_id is null | 0 rows with null customer_id | High | Automated | STM: PK |
| TC05 | NK null check | n/a | n/a | **Not applicable**: this table has no separate natural key. If email were treated as the NK it would fail for customer 4, so clarify with the BA whether email is mandatory | Low | n/a | Clarification |
| TC06 | FK null check and referential integrity | n/a | n/a | **Not applicable**: single table, no FK. Applies once an ORDERS table is added | Low | n/a | n/a |
| TC07 | Reconciliation: sum of order_amount | Duplicate rule applied to source first | Compare SUM(order_amount) of distinct source rows with target | Both = 1397.89 (the raw file sums to 1707.89 because customer 5 is counted twice) | High | Automated | AC: total order amount unchanged |
| TC08 | Reconciliation: min and max of order_amount | Same as TC07 | Compare MIN and MAX in source and target | Min = 45.90, Max = 310.00 in both | Medium | Automated | AC: total order amount unchanged |
| TC09 | Name in proper case | Source has lowercase names | Check full_name equals INITCAP(first_name) + space + INITCAP(last_name) for each customer | Every full_name matches, e.g. john smith becomes John Smith | High | Automated | STM: FULL_NAME |
| TC10 | Email in lowercase | Source has mixed-case emails | Check no target email differs from its lowercase form | All non-null emails are lowercase, e.g. JOHN.SMITH@EMAIL.COM becomes john.smith@email.com | High | Automated | STM: EMAIL |
| TC11 | Country in uppercase | Source has lowercase countries | Check no target country differs from its uppercase form | All countries uppercase, e.g. usa becomes USA | High | Automated | STM: COUNTRY |
| TC12 | Null email preserved | Customer 4 has no email | Check customer 4 email in target | Email is NULL, not an empty string and not the text 'NULL' | Medium | Automated | STM: EMAIL |
| TC13 | Row-level accuracy | Expected data derived from the CSV using the STM rules | Compare every row and column of expected data with target | No differences in either direction | High | Automated | STM |
| TC14 | Load audit | COPY INTO run | Check the COPY INTO result | 11 rows parsed and loaded, 0 errors | Medium | Manual | Load log |
| TC15 | Re-run does not duplicate data | Load already completed | Run the load script a second time, then repeat TC01 and TC03 | Row count stays 10, no duplicate IDs | Medium | Manual | Reliability |
| TC16 | Bad data rejected | Add a row with text in order_amount to a test file | Run COPY INTO | Load reports an error for that row, and no bad value reaches the target | Medium | Manual | Data quality |
