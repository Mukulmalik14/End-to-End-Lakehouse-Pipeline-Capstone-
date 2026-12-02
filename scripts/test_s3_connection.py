import os

import boto3
from dotenv import load_dotenv

load_dotenv()

AWS_REGION = os.getenv("AWS_REGION", "ap-southeast-2")
S3_BUCKET_NAME = os.getenv("S3_BUCKET_NAME")

def main():
    if not S3_BUCKET_NAME:
        raise ValueError("S3_BUCKET_NAME is missing from .env")

    print("Connecting to Amazon S3...")

    session = boto3.Session(region_name=AWS_REGION)

    s3 = session.client("s3")

    response = s3.get_bucket_location(
        Bucket=S3_BUCKET_NAME
    )

    bucket_region = response["LocationConstraint"]

    print("S3 connection successful!")
    print("Bucket:", S3_BUCKET_NAME)
    print("Configured region:", AWS_REGION)
    print("Actual bucket region:", bucket_region)

    objects = s3.list_objects_v2(
        Bucket=S3_BUCKET_NAME
    )

    print("Objects currently in bucket:", objects.get("KeyCount", 0))


if __name__ == "__main__":
    main()