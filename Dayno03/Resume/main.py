from fastapi import FastAPI
from sqlalchemy.orm import Session
from dotenv import load_dotenv
from db import database


# Load environment variables
load_dotenv()

# Create FastAPI app
app = FastAPI()

# Create DB tables
database.Base.metadata.create_all(bind=database.engine)

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get('/')
async def get_data():
    return {"message": "hello world"}

