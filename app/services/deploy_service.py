import boto3
import os
import json
import time
from app.config import Config


def save_weather_data(city: str, data: dict):
    timestamp = int(time.time())  # Ensuring timestamp is an integer for filenames
    file_path = os.path.join(Config.LOCAL_STORAGE_PATH, f"{city}_{timestamp}.json")
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    
    # Save Locally ./data
    with open(file_path, "w") as f:
        json.dump(data, f)
    
    # Upload to S3 Bucket
    try:
        s3 = boto3.client(
            "s3",
            aws_access_key_id=Config.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=Config.AWS_SECRET_ACCESS_KEY,
            region_name=Config.AWS_REGION,
        )
        # Upload the file
        s3.upload_file(file_path, Config.S3_BUCKET_NAME, f"{city}_{timestamp}.json")
        print("File uploaded to S3 successfully!")
    except Exception as e:
        raise RuntimeError(f"Failed to upload file to S3: {e}")
    
    return file_path
