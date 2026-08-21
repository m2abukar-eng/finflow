CREATE TABLE dim_customer (
    customer_key SERIAL PRIMARY KEY,
    customer_id VARCHAR(20) UNIQUE NOT NULL,
    customer_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL,
    city VARCHAR(100) NOT NULL
);

CREATE TABLE dim_merchant (
    merchant_key SERIAL PRIMARY KEY,
    merchant_name VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE dim_category (
    category_key SERIAL PRIMARY KEY,
    category_name VARCHAR(50) UNIQUE NOT NULL
);

CREATE TABLE dim_date (
    date_key SERIAL PRIMARY KEY,
    full_date DATE UNIQUE NOT NULL,
    year INT NOT NULL,
    month INT NOT NULL,
    day INT NOT NULL,
    quarter INT NOT NULL
);

CREATE TABLE fact_transactions (
    transaction_id VARCHAR(20) PRIMARY KEY,
    customer_key INT NOT NULL,
    merchant_key INT NOT NULL,
    category_key INT NOT NULL,
    date_key INT NOT NULL,
    amount NUMERIC(10,2) NOT NULL,

    FOREIGN KEY (customer_key) REFERENCES dim_customer(customer_key),
    FOREIGN KEY (merchant_key) REFERENCES dim_merchant(merchant_key),
    FOREIGN KEY (category_key) REFERENCES dim_category(category_key),
    FOREIGN KEY (date_key) REFERENCES dim_date(date_key)
);