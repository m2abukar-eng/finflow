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

with open("data/customers.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    with connection.cursor() as cursor:
        for customer in reader:
            cursor.execute(
                """
                INSERT INTO customers (
                    customer_id,
                    customer_name,
                    email,
                    city
                )
                VALUES (%s, %s, %s, %s)
                ON CONFLICT (customer_id) DO UPDATE SET
                    customer_name = EXCLUDED.customer_name,
                    email = EXCLUDED.email,
                    city = EXCLUDED.city
                """,
                (
                    customer["customer_id"],
                    customer["customer_name"],
                    customer["email"],
                    customer["city"]
                )
            )

connection.commit()
connection.close()

print("Successfully loaded customers into PostgreSQL!")