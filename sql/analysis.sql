-- Total number of transactions
SELECT COUNT(*)
FROM transactions;

-- Total transaction value
SELECT SUM(amount)
FROM transactions;

-- Average transaction amount
SELECT AVG(amount)
FROM transactions;

-- Total spend by category
SELECT category, SUM(amount) AS total_spend
FROM transactions
GROUP BY category;

-- Transaction count by merchant
SELECT merchant, COUNT(*) AS transaction_count
FROM transactions
GROUP BY merchant;

-- Customer transaction details
SELECT
    transactions.transaction_id,
    customers.customer_name,
    customers.city,
    transactions.merchant,
    transactions.amount
FROM transactions
JOIN customers
ON transactions.customer_id = customers.customer_id
LIMIT 20;

-- Total spend by customer
SELECT
    customers.customer_id,
    customers.customer_name,
    SUM(transactions.amount) AS total_spend
FROM transactions
JOIN customers
ON transactions.customer_id = customers.customer_id
GROUP BY customers.customer_id, customers.customer_name
ORDER BY total_spend DESC;