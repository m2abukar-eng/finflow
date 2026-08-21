import csv
import psycopg

import os
from dotenv import load_dotenv

load_dotenv()

db_name = os.getenv("DB_NAME")
db_user = os.getenv("DB_USER")
db_password = os.getenv("DB_PASSWORD")
db_host = os.getenv("DB_HOST")
db_port = os.getenv("DB_PORT")

connection = psycopg.connect(
    dbname=db_name,
    user=db_user,
    password=db_password,
    host=db_host,
    port=db_port
)

print("Connected to PostgreSQL successfully!")

with open("data/transactions.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    with connection.cursor() as cursor:
            for transaction in reader:
                cursor.execute(
                    """
                    INSERT INTO transactions (
                        transaction_id,
                        customer_id,
                        amount,
                        merchant,
                        category,
                        transaction_timestamp
                    ) VALUES (%s, %s, %s, %s, %s, %s)
                    ON CONFLICT (transaction_id) DO UPDATE SET
                        customer_id = EXCLUDED.customer_id,
                        amount = EXCLUDED.amount,
                        merchant = EXCLUDED.merchant,
                        category = EXCLUDED.category,
                        transaction_timestamp = EXCLUDED.transaction_timestamp
                    """,
                    (
                        transaction["transaction_id"],
                        transaction["customer_id"],
                        transaction["amount"],
                        transaction["merchant"],
                        transaction["category"],
                        transaction["timestamp"]
                    )

                )

connection.commit()
connection.close()

print("Successfully loaded transactions into PostgreSQL!")