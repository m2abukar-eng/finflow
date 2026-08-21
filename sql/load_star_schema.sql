INSERT INTO dim_customer (
    customer_id,
    customer_name,
    email,
    city
)
SELECT
    customer_id,
    customer_name,
    email,
    city
FROM customers;

INSERT INTO dim_merchant (
    merchant_name
)
SELECT DISTINCT
    merchant
FROM transactions;

INSERT INTO dim_category (
    category_name
)
SELECT DISTINCT
    category
FROM transactions;

INSERT INTO dim_date (
    full_date,
    year,
    month,
    day,
    quarter
)
SELECT DISTINCT
    transaction_timestamp::DATE,
    EXTRACT(YEAR FROM transaction_timestamp),
    EXTRACT(MONTH FROM transaction_timestamp),
    EXTRACT(DAY FROM transaction_timestamp),
    EXTRACT(QUARTER FROM transaction_timestamp)
FROM transactions;

INSERT INTO fact_transactions (
    transaction_id,
    customer_key,
    merchant_key,
    category_key,
    date_key,
    amount
)
SELECT
    t.transaction_id,
    dc.customer_key,
    dm.merchant_key,
    dcat.category_key,
    dd.date_key,
    t.amount
FROM transactions t
JOIN dim_customer dc
    ON t.customer_id = dc.customer_id
JOIN dim_merchant dm
    ON t.merchant = dm.merchant_name
JOIN dim_category dcat
    ON t.category = dcat.category_name
JOIN dim_date dd
    ON t.transaction_timestamp::DATE = dd.full_date;