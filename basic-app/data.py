import boto3
from botocore.handlers import validate_bucket_name
import datetime
from typing import List
import json
import argparse


s3 = boto3.resource('s3', endpoint_url='https://s3.eidf.ac.uk')
s3.meta.client.meta.events.unregister('before-parameter-build.s3', validate_bucket_name)


def upload_report(report_file: str):
    """
    Uploads a report file to the S3 bucket 'cirrus-benchmarks' with the current date as a prefix.

    Args:
        report_file (str): The path to the report file to be uploaded.
    """
    bucket = s3.Bucket('cirrus-benchmarks')
    # ISO formatted date
    date = datetime.datetime.now().isoformat()
    bucket.upload_file(report_file, f'{date}/{report_file}')
    print(f"Uploaded {report_file} to cirrus-benchmarks/{date}/")

def get_report_names() -> List[str]:
    """
    Lists all report files in the S3 bucket 'cirrus-benchmarks'.
    """
    bucket = s3.Bucket('cirrus-benchmarks')

    report_names = [obj.key for obj in bucket.objects.all()]
    return report_names

def load_report(report_name: str) -> dict:
    """
    Opens a json report file from the S3 bucket 'cirrus-benchmarks'.

    Args:
        report_name (str): The name of the report file to be opened.
    Returns:
        dict: The content of the json report file as a dictionary.
    """
    bucket = s3.Bucket('cirrus-benchmarks')
    obj = bucket.Object(report_name)
    response = obj.get()
    data = response['Body'].read().decode('utf-8')
    json_data = json.loads(data)

    return json_data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Manage report files on S3.")
    parser.add_argument('--upload', type=str, help='The path to the report file to be uploaded.')
    parser.add_argument('--list', action='store_true', help='List all report files in the S3 bucket.')
    
    args = parser.parse_args()

    if args.upload:
        upload_report(args.upload)
    
    if args.list:
        print(",".join(get_report_names()))