import subprocess
import sys
import logging
import time


logging.basicConfig(
    filename="logs/finflow_pipeline.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


def run_step(step_name, script_path, max_retries=2):
    attempt = 1

    while attempt <= max_retries:
        logging.info(
            f"Starting {step_name} - attempt {attempt}"
        )

        print(
            f"\nStarting: {step_name} "
            f"(attempt {attempt})"
        )

        result = subprocess.run(
            [sys.executable, script_path],
            check=False
        )

        if result.returncode == 0:
            logging.info(f"SUCCESS: {step_name}")
            print(f"[SUCCESS] {step_name}")
            return

        logging.error(
            f"FAILED: {step_name} - attempt {attempt}"
        )

        print(f"[FAILED] {step_name}")

        attempt += 1

        if attempt <= max_retries:
            print("Retrying in 3 seconds...")
            time.sleep(3)

    logging.critical(
        f"Pipeline stopped because {step_name} failed."
    )

    print(
        f"[PIPELINE STOPPED] {step_name} "
        "failed after all retries."
    )

    sys.exit(1)


logging.info("FINFLOW PIPELINE STARTED")
print("=== FINFLOW PIPELINE STARTED ===")

run_step(
    "Generate transactions",
    "src/generate_transactions.py"
)

run_step(
    "Generate customers",
    "src/generate_customers.py"
)

run_step(
    "Validate transactions",
    "src/validate_transactions.py"
)

run_step(
    "Load transactions to PostgreSQL",
    "src/load_to_postgres.py"
)

run_step(
    "Load customers to PostgreSQL",
    "src/load_customers.py"
)

run_step(
    "Upload data to S3",
    "src/upload_to_s3.py"
)

logging.info("FINFLOW PIPELINE COMPLETED")
print("\n=== FINFLOW PIPELINE COMPLETED ===")