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

-- ============================================
-- STAR SCHEMA DATA QUALITY CHECKS
-- ============================================

-- 1. Fact table should contain 1000 transactions
SELECT COUNT(*) AS fact_transaction_count
FROM fact_transactions;

-- 2. Transaction IDs must be unique
SELECT
    transaction_id,
    COUNT(*)
FROM fact_transactions
GROUP BY transaction_id
HAVING COUNT(*) > 1;

-- 3. Important fact-table fields cannot be NULL
SELECT *
FROM fact_transactions
WHERE customer_key IS NULL
   OR merchant_key IS NULL
   OR category_key IS NULL
   OR date_key IS NULL
   OR amount IS NULL;

-- 4. Transaction amounts must be positive
SELECT *
FROM fact_transactions
WHERE amount <= 0;

-- 5. Reconcile source transactions against warehouse
SELECT
    (SELECT COUNT(*) FROM transactions) AS source_count,
    (SELECT COUNT(*) FROM fact_transactions) AS warehouse_count;