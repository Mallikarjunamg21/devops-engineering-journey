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

ssm = boto3.client(
    "ssm",
    aws_access_key_id=access_key_id,
    aws_secret_access_key=secret_access_key,
    region_name=region_name,
)

parameter_name = "/devops-learning/demo-message"
parameter_value = "Hello from AWS Systems Manager Parameter Store"

ssm.put_parameter(
    Name=parameter_name,
    Value=parameter_value,
    Type="String",
    Overwrite=True,
)
print(f"Stored parameter: {parameter_name}")

response = ssm.get_parameter(Name=parameter_name)
print("Parameter value:", response["Parameter"]["Value"])
