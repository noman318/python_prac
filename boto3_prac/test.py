
import boto3

# Connect to local Floci
s3 = boto3.client(
    "s3",
    endpoint_url="http://localhost:4566",
    region_name="ap-south-1",
    aws_access_key_id="test",
    aws_secret_access_key="test"
)

bucket_name = "python-floci-bucket"

# Create bucket
response = s3.create_bucket(
    Bucket=bucket_name,
    CreateBucketConfiguration={
        "LocationConstraint": "ap-south-1"
    }
)

print("Bucket created successfully!")

# List buckets
response = s3.list_buckets()

print("\nAvailable buckets:")

for bucket in response["Buckets"]:
    print(bucket["Name"])
