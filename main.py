from fastapi import FastAPI
from dotenv import load_dotenv
import os

# Load variables from .env file
load_dotenv()  
app = FastAPI()

@app.get("/")
def read_root():
    return {"Message": os.getenv("MongoDbStringConnection")}
