import random
import csv
from datetime import datetime, timedelta

merchants = [ 
    "Walmart",
    "Amazon", 
    "Starbucks",
    "Shell",
    "Uber",
    "Netflix"
]

merchants_categories = { 
    "Walmart": "Groceries",
    "Amazon": "Shopping",
    "Starbucks": "Dining",
    "Shell": "Gas",
    "Uber": "Transportation",
    "Netflix": "Entertainment"
}

transactions = []

for i in range(1000):
    merchant = random.choice(merchants)

    transaction = {
        "transaction_id": f"TXN{i + 1:05}",
        "customer_id": f"CUST{random.randint(1, 100):03}",
        "amount": round(random.uniform(5, 500), 2),
        "merchant": merchant,
        "category": merchants_categories[merchant],
        "timestamp": (datetime.now() - timedelta(days=random.randint(0, 30))).strftime("%Y-%m-%d %H:%M:%S") 
    }

    transactions.append(transaction)


with open("data/transactions.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=transactions[0].keys())
    writer.writeheader()
    writer.writerows(transactions)


print(f"Successfully generated {len(transactions)} transactions .")

