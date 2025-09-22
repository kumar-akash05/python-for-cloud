"""
This is the s3 back 

boto3 -> used for aws task using pyhton
"""
import boto3
s3 = boto3.resource("s3", region_name="ap-south-1")
s3 = boto3.resource("s3")
def show_buckets(s3):
    for bucket in s3.buckets.all():
        print(bucket.name)

def create_bucket(s3):
    s3.create_bucket(Bucket="python--devops",
                     CreateBucketConfiguration={
                         'LocationConstraint':'ap-south-1',
                     },)       
create_bucket(s3) 
print("|  Here printed Your 'NEW' bucket  |")
show_buckets(s3)
print("|  Here printed all bucket from your aws console |")