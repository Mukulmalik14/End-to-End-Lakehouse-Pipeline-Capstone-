from datetime import datetime, timezone

from ecommerce_lakehouse.config.settings import settings
from ecommerce_lakehouse.ingestion.extract import (
    SOURCE_TABLES,
    extract_table_in_batches,
)
from ecommerce_lakehouse.ingestion.serialize import records_to_jsonl
from ecommerce_lakehouse.ingestion.s3 import (
    get_s3_client,
    upload_jsonl_to_s3,
)


def run_ingestion():
    """
    Extract all source PostgreSQL tables and upload
    them to the S3 raw landing zone.
    """

    bucket_name = settings.s3_bucket_name

    if not bucket_name:
        raise ValueError("S3_BUCKET_NAME is not configured")

    s3_client = get_s3_client()

    # One run ID shared by all six tables.
    ingestion_time = datetime.now(timezone.utc)

    run_id = ingestion_time.strftime("%Y%m%dT%H%M%SZ")
    ingestion_date = ingestion_time.strftime("%Y-%m-%d")

    print("=" * 60)
    print("ECOMMERCE POSTGRESQL TO S3 INGESTION")
    print("=" * 60)

    total_records = 0

    for table_name in SOURCE_TABLES:

        print(f"\nExtracting table: {table_name}")

        table_records = 0
        batch_number = 0

        for batch in extract_table_in_batches(table_name):

            batch_number += 1

            jsonl_content = records_to_jsonl(batch)

            s3_key = (
                f"raw/postgres/{table_name}/"
                f"ingestion_date={ingestion_date}/"
                f"run_id={run_id}/"
                f"part-{batch_number:05d}.jsonl"
            )

            upload_jsonl_to_s3(
                s3_client=s3_client,
                bucket_name=bucket_name,
                s3_key=s3_key,
                content=jsonl_content,
            )

            batch_count = len(batch)
            table_records += batch_count

            print(
                f"Uploaded batch {batch_number}: "
                f"{batch_count} records"
            )

            print(f"S3 key: {s3_key}")

        print(
            f"Completed {table_name}: "
            f"{table_records} records in {batch_number} batches"
        )

        total_records += table_records

    print("\n" + "=" * 60)
    print("INGESTION COMPLETED")
    print("=" * 60)

    print("Total tables:", len(SOURCE_TABLES))
    print("Total records:", total_records)
    print("S3 bucket:", bucket_name)
    print("Ingestion run ID:", run_id)

    return {
        "run_id": run_id,
        "total_tables": len(SOURCE_TABLES),
        "total_records": total_records,
    }