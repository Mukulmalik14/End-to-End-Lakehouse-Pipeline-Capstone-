import boto3

from ecommerce_lakehouse.config.settings import settings


def get_s3_client():
    """
    Create an S3 client using the configured AWS credentials.
    """

    return boto3.Session(
        region_name=settings.aws_region
    ).client("s3")


def upload_jsonl_to_s3(
    s3_client,
    bucket_name: str,
    s3_key: str,
    content: str,
):
    """
    Upload JSONL content to an S3 object.
    """

    response = s3_client.put_object(
        Bucket=bucket_name,
        Key=s3_key,
        Body=content.encode("utf-8"),
        ContentType="application/x-ndjson",
    )

    return response