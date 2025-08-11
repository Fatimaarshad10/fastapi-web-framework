from fastapi import FastAPI , HTTPException , Depends
from pydantic import BaseModel
from typing import List , Annotated
import models
from database import engine , SessionLocal 
from sqlalchemy.orm import Session

api = FastAPI()
models.Base.metadata.create_all(bind=engine)

class ChoiceBase(BaseModel):
    choice_text : str
    is_correct : bool

class QuestionBase(BaseModel):
    question_text : str
    choices : List[ChoiceBase]

def get_db ():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]
# Api End point 
# Data Model

@api.get('/questions/{id}')
async def get_questions(id : int , db : db_dependency):
    question= models.Questions
    result = db.query(question).filter(question.id == id).first()
    if not result:
        raise HTTPException(status_code=404 , detail="Question is not found")
    return result


@api.get('/choices/{question_id}')
async def get_choices(question_id : int , db : db_dependency):
    choices= models.Choices
    result = db.query(choices).filter(choices.question_id == question_id).all()
    if not result:
        raise HTTPException(status_code=404 , detail="Choices is not found")
    return result


@api.post('/questions')
async def create_question(question : QuestionBase , db : db_dependency):
    db_questions = models.Questions(
        question_text = question.question_text
        )
    db.add(db_questions) #add
    db.commit() #save
    db.refresh(db_questions) #reload new object id
    for choice in question.choices:
        db_choice = models.Choices(
            choice_text = choice.choice_text ,
            is_correct = choice.is_correct,
            question_id = db_questions.id
        )
        db.add(db_choice)
    db.commit()

