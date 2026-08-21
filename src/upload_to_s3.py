import boto3

s3 = boto3.client("s3")

bucket_name = "finflow-data-lake-2026"

transactions_file = "data/transactions.csv"
transactions_key = "raw/transactions/transactions.csv"

customers_file = "data/customers.csv"
customers_key = "raw/customers/customers.csv"

s3.upload_file(
    transactions_file,
    bucket_name,
    transactions_key
)

s3.upload_file(
    customers_file,
    bucket_name,
    customers_key
)

print("Successfully uploaded transactions.csv and customers.csvto S3!")