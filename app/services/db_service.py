import boto3
import uuid
import time
from app.config import Config


def log_event(city: str, file_path: str):
    # Initialize DynamoDB resource
    dynamodb = boto3.resource(
        "dynamodb",
        aws_access_key_id=Config.AWS_ACCESS_KEY_ID,
        aws_secret_access_key=Config.AWS_SECRET_ACCESS_KEY,
        region_name=Config.AWS_REGION
    )
    
    # Access the DynamoDB table
    table = dynamodb.Table(Config.DYNAMODB_TABLE_NAME)
    
    # Create the event data
    event = {
        "id": str(uuid.uuid4()),
        "city": city,
        "file_path": file_path,
        "timestamp": int(time.time())
    }
    
    # Put the item into the table
    try:
        table.put_item(Item=event)
        print(f"Event logged successfully: {event}")
    except Exception as e:
        raise RuntimeError(f"Failed to log event in DynamoDB: {e}")
