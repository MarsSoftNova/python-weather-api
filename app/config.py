import os

from dotenv import load_dotenv

load_dotenv()

class Config:
  API_KEY = os.getenv('API_KEY')
  S3_BUCKET_NAME = os.getenv('S3_BUCKET_NAME')
  AWS_ACCESS_KEY_ID = os.getenv('AWS_ACCESS_KEY_ID')
  AWS_SECRET_ACCESS_KEY = os.getenv('AWS_SECRET_ACCESS_KEY')
  LOCAL_STORAGE_PATH = os.getenv('LOCAL_STORAGE_PATH')
  AWS_REGION = os.getenv("AWS_REGION")
  DYNAMODB_TABLE_NAME = os.getenv("DYNAMODB_TABLE_NAME")