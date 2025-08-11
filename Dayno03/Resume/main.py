from fastapi import FastAPI, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
import os, json, fitz, re
from dotenv import load_dotenv
from db import database
from Schema import schemas
from controller import resumeController
from transformers import pipeline

# Load environment variables
load_dotenv()

# Create FastAPI app
app = FastAPI()

# Create DB tables
database.Base.metadata.create_all(bind=database.engine)

# Hugging Face model for text-to-text generation
resume_parser = pipeline("text2text-generation", model="google/flan-t5-large")

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get('/')
async def get_data():
    return {"message": "hello world"}

def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Extracts all text from a PDF file."""
    with fitz.open(stream=file_bytes, filetype="pdf") as doc:
        text = ""
        for page in doc:
            text += page.get_text()
    return text

def ask_huggingface(resume_text: str) -> dict:
    """Uses Hugging Face model to parse resume text into structured JSON."""
    prompt = f"""
    You are a JSON generator.
    Extract the following fields from the resume text:
    - name
    - skills
    - experience
    - education

    Output ONLY valid JSON in this exact format:
    {{
        "name": "...",
        "skills": "...",
        "experience": "...",
        "education": "..."
    }}

    Resume text:
    {resume_text}
    """

    result = resume_parser(prompt, max_length=512)
    generated = result[0]["generated_text"]

    # Extract JSON block using regex
    match = re.search(r"\{.*\}", generated, re.DOTALL)
    if not match:
        raise Exception("No JSON object found in model output.")

    json_str = match.group()

    try:
        extracted_data = json.loads(json_str)
    except json.JSONDecodeError as e:
        raise Exception(f"Invalid JSON returned: {e}")

    return extracted_data

@app.post('/upload_resume', response_model=schemas.ResumeOut)
async def upload_resume(file: UploadFile = File(...), db: Session = Depends(get_db)):
    content = await file.read()
    resume_text = extract_text_from_pdf(content)

    try:
        extracted = ask_huggingface(resume_text)
        resume_data = schemas.ResumeCreate(**extracted)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error processing resume: {str(e)}")

    return resumeController.create_resume(db, resume_data)
