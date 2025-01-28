import boto3
from botocore.exceptions import ClientError
from app.config import Config

def create_weather_logs_table():  # Create a DynamoDB table to store weather logs
  dynamodb = boto3.client(
    "dynamodb",
    region_name = Config.AWS_REGION,
    aws_access_key_id = Config.AWS_ACCESS_KEY_ID,
    aws_secret_access_key = Config.AWS_SECRET_ACCESS_KEY
  )
  
  try:
    response = dynamodb.create_table(
      TableName = Config.DYNAMODB_TABLE_NAME,
      KeySchema = [
        {
          "AttributeName": "city",
          "KeyType": "HASH"
        },
        {
          "AttributeName": "timestamp",
          "KeyType": "RANGE"
        }
      ],
      AttributeDefinitions = [
        {
          "AttributeName": "city",
          "AttributeType": "S"
        },
        {
          "AttributeName": "timestamp",
          "AttributeType": "N"
        }
      ],
      ProvisionedThroughput = {
        "ReadCapacityUnits": 5,
        "WriteCapacityUnits": 5
      },
    )
    print(f"Table {Config.DYNAMODB_TABLE_NAME} created successfully. {response["TableDescription"]["TableStatus"]}")
    
  except ClientError as e:
    if e.response["Error"]["Code"] == "ResourceInUseException":
      print(f"Table {Config.DYNAMODB_TABLE_NAME} already exists.")
    else:
      print(f"Error creating table: {e.response['Error']['Message']}")
  
  else:
    print(f"Table {Config.DYNAMODB_TABLE_NAME} created successfully.")
    
if __name__ == "__main__":
  create_weather_logs_table()