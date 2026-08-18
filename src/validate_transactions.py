import csv

merchant_categories = {
    "Walmart": "Groceries",
    "Amazon": "Shopping",
    "Starbucks": "Dining",
    "Shell": "Gas",
    "Uber": "Transportation",
    "Netflix": "Entertainment"
}
valid_transactions = []
invalid_transactions = []

with open("data/transactions.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for transaction in reader:
        is_valid = True

        try:
            amount = float(transaction["amount"])
            if amount <= 0:
                is_valid = False
        except ValueError:
            is_valid = False

        if not transaction["transaction_id"]:
            is_valid = False

        if not transaction["customer_id"]:
            is_valid = False

        merchant = transaction["merchant"]
        catergory = transaction["category"]

        if merchant not in merchant_categories:
            is_valid = False
        elif merchant_categories[merchant] != catergory:
            is_valid = False

        if is_valid:
            valid_transactions.append(transaction)
        else:
            invalid_transactions.append(transaction)

print(f"Valid transactions: {len(valid_transactions)}")
print(f"Invalid transactions: {len(invalid_transactions)}")