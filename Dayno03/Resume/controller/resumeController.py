from sqlalchemy.orm import Session
from models import model
from Schema import schemas

def create_resume(db: Session, resume: schemas.ResumeCreate):
    db_resume = model.Resume(**resume.dict())
    db.add(db_resume)
    db.commit()
    db.refresh(db_resume)
    return db_resume
