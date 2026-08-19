-- Check transaction row count
SELECT COUNT(*) AS transaction_count
FROM transactions;

-- Check customer row count
SELECT COUNT(*) AS customer_count
FROM customers;

-- Find invalid transaction amounts
SELECT *
FROM transactions
WHERE amount <= 0;

-- Find transactions with missing customer matches
SELECT
    transactions.transaction_id,
    transactions.customer_id
FROM transactions
LEFT JOIN customers
ON transactions.customer_id = customers.customer_id
WHERE customers.customer_id IS NULL;