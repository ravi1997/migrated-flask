#!/usr/bin/env python3
# RIDP Bootstrap Script

# PostgreSQL bootstrap
import psycopg2, os, time
db_host = os.getenv("DB_HOST", "shared-postgres")
db_pass = os.getenv("DB_PASSWORD", "postgres")
db_name = os.getenv("DB_NAME", "migrated_flask_db")

print(f"⏳ Waiting for {db_host}...")
for _ in range(30):
    try:
        conn = psycopg2.connect(host=db_host, user="postgres", password=db_pass, dbname="postgres")
        conn.autocommit = True
        cur = conn.cursor()
        cur.execute("SELECT 1 FROM pg_database WHERE datname = %s", (db_name,))
        if not cur.fetchone():
            cur.execute(f"CREATE DATABASE {db_name}")
            print(f"✅ Created database: {db_name}")
        else:
            print(f"ℹ️  Database {db_name} already exists.")
        conn.close()
        break
    except Exception as e:
        print(f"   Retrying... ({e})")
        time.sleep(2)

# S3 bootstrap
import boto3, os
s3_endpoint = os.getenv("S3_ENDPOINT", os.getenv("AWS_ENDPOINT_URL", "http://shared-s3:3900"))
s3_access = os.getenv("AWS_ACCESS_KEY_ID", "minioadmin")
s3_secret = os.getenv("AWS_SECRET_ACCESS_KEY", "minioadmin")
s3_buckets = os.getenv("S3_BUCKETS", "migrated-flask-uploads").split(",")

s3 = boto3.client("s3", endpoint_url=s3_endpoint, aws_access_key_id=s3_access, aws_secret_access_key=s3_secret)
for bucket in s3_buckets:
    bucket = bucket.strip()
    try:
        s3.create_bucket(Bucket=bucket)
        print(f"✅ Created S3 bucket: {bucket}")
    except s3.exceptions.BucketAlreadyOwnedByYou:
        print(f"ℹ️  S3 bucket {bucket} already exists.")
    except Exception as e:
        print(f"⚠️  Could not create bucket {bucket}: {e}")
