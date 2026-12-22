import os
from pathlib import Path

import boto3
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(env_path)

access_key_id = os.getenv("ACCESS_KEY_ID")
secret_access_key = os.getenv("SECRET_ACCESS_KEY")
region_name = os.getenv("AWS_DEFAULT_REGION")

if not access_key_id or not secret_access_key or not region_name:
    raise RuntimeError(
        "Set ACCESS_KEY_ID, SECRET_ACCESS_KEY, and AWS_DEFAULT_REGION in aws/.env"
    )

s3 = boto3.resource(
    "s3",
    aws_access_key_id=access_key_id,
    aws_secret_access_key=secret_access_key,
    region_name=region_name,
)

# Get all buckets
for bucket in s3.buckets.all():
    print(bucket.name)

#create a new bucket
new_bucket_name = "mg21-createndelete-bucket"

# Check if the bucket already exists
existing_buckets = [bucket.name for bucket in s3.buckets.all()]
if new_bucket_name in existing_buckets:
    print(f"Bucket '{new_bucket_name}' already exists.")
else:
    # Create the new bucket
    s3.create_bucket(
        Bucket=new_bucket_name,
        CreateBucketConfiguration={"LocationConstraint": region_name},
    )
    print(f"Bucket '{new_bucket_name}' created successfully.") 

# Delete the bucket
try:
    s3.Bucket(new_bucket_name).delete()
    print(f"Bucket '{new_bucket_name}' deleted successfully.")
except Exception as e:  
    print(f"Error deleting bucket '{new_bucket_name}': {e}")    

#upload an object to the bucket
#to bucket name and object key, you can use the following code snippet:
object_key = "docker-app/backend/names.txt"
bucket_name = "mg21-cloud-project-dec2026"
source_file = Path(__file__).resolve().parents[2] / "docker-app" / "backend" / "names.txt"
downloaded_file = Path(__file__).resolve().parent / "downloaded_names.txt"
try:
    s3.Bucket(bucket_name).upload_file(str(source_file), object_key)
    print(f"Object '{object_key}' uploaded successfully to bucket '{bucket_name}'.")
except Exception as e:
    print(f"Error uploading object '{object_key}' to bucket '{bucket_name}': {e}")

#download an object from the bucket
try:
    s3.Bucket(bucket_name).download_file(object_key, str(downloaded_file))
    print(f"Object '{object_key}' downloaded successfully to '{downloaded_file}'.")
except Exception as e:
    print(f"Error downloading object '{object_key}' from bucket '{bucket_name}': {e}")

