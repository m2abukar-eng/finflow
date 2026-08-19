import csv
import random

cities = [
    "Toronto",
    "Vaughan",
    "Richmond Hill",
    "Mississauga",
    "Brampton",
    "Markham"
]

cities = [
    "Toronto",
    "Vaughan",
    "Richmond Hill",
    "Mississauga",
    "Brampton",
    "Markham"
]

customers = []

for i in range(1, 101):
    customer = {
        "customer_id": f"CUST{i:03}",
        "customer_name": f"Customer {i}",
        "email": f"customer{i}@example.com",
        "city": random.choice(cities)
    }

    customers.append(customer)

with open("data/customers.csv", "w", newline="") as file:
        fieldnames = ["customer_id", "customer_name", "email", "city"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(customers)
        