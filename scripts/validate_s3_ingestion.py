import argparse
import json

from sqlalchemy import text

from ecommerce_lakehouse.config.settings import settings
from ecommerce_lakehouse.database.connection import engine
from ecommerce_lakehouse.ingestion.extract import SOURCE_TABLES
from ecommerce_lakehouse.ingestion.serialize import serialize_value


def normalize_record(record):
    """
    Convert database values into the same JSON-compatible
    representation used by the ingestion pipeline.
    """
    return json.loads(
        json.dumps(record, default=serialize_value)
    )


def get_postgres_records(table_name):
    query = text(
        f"SELECT * FROM public.{table_name} ORDER BY 1"
    )

    with engine.connect() as connection:
        result = connection.execute(query)

        return [
            normalize_record(dict(row))
            for row in result.mappings()
        ]


def get_s3_records(s3_client, table_name, run_id):
    prefix = f"raw/postgres/{table_name}/"

    paginator = s3_client.get_paginator("list_objects_v2")

    s3_records = []
    matching_files = []

    for page in paginator.paginate(
        Bucket=settings.s3_bucket_name,
        Prefix=prefix,
    ):
        for obj in page.get("Contents", []):
            key = obj["Key"]

            if f"run_id={run_id}/" not in key:
                continue

            matching_files.append(key)

    matching_files.sort()

    for key in matching_files:
        response = s3_client.get_object(
            Bucket=settings.s3_bucket_name,
            Key=key,
        )

        for line in response["Body"].iter_lines():
            if line:
                s3_records.append(json.loads(line))

    return s3_records, matching_files


def validate_ingestion(run_id):
    import boto3

    if not settings.s3_bucket_name:
        raise ValueError("S3_BUCKET_NAME is missing")

    s3_client = boto3.client(
        "s3",
        region_name=settings.aws_region,
    )

    print("=" * 65)
    print("POSTGRESQL VS S3 DATA VALIDATION")
    print("=" * 65)

    all_valid = True
    total_postgres = 0
    total_s3 = 0

    for table_name in SOURCE_TABLES:

        print(f"\nValidating table: {table_name}")

        postgres_records = get_postgres_records(table_name)

        s3_records, files = get_s3_records(
            s3_client,
            table_name,
            run_id,
        )

        postgres_count = len(postgres_records)
        s3_count = len(s3_records)

        total_postgres += postgres_count
        total_s3 += s3_count

        content_matches = postgres_records == s3_records

        print("PostgreSQL records:", postgres_count)
        print("S3 records:", s3_count)
        print("S3 files:", len(files))

        if postgres_count == s3_count and content_matches:
            print("RESULT: PASSED")
        else:
            print("RESULT: FAILED")
            all_valid = False

            if postgres_count != s3_count:
                print("Reason: Record count mismatch")

            if postgres_count == s3_count and not content_matches:
                print("Reason: Record content or ordering mismatch")

    print("\n" + "=" * 65)
    print("VALIDATION SUMMARY")
    print("=" * 65)

    print("PostgreSQL total:", total_postgres)
    print("S3 total:", total_s3)

    if all_valid:
        print("FINAL RESULT: ALL TABLES PASSED")
    else:
        print("FINAL RESULT: VALIDATION FAILED")

    return all_valid


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--run-id",
        required=True,
        help="Ingestion run ID printed by the ingestion pipeline",
    )

    args = parser.parse_args()

    success = validate_ingestion(args.run_id)

    if not success:
        raise SystemExit(1)