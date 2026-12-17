from fastapi import FastAPI , APIRouter
from dotenv import load_dotenv 
import os


load_dotenv(".env")  # Load environment variables from .env file

base_router = APIRouter()

@base_router.get("/")
def welcome_message():
    app_name = os.getenv("APP_NAME") 
    app_version = os.getenv("APP_VERSION")
    return {
        'app_name': app_name,
        'app_version': app_version,
    } 

