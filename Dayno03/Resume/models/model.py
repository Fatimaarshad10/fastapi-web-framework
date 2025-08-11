from sqlalchemy import Column, Integer, String
from db import database

class Resume(database.Base):
    __tablename__ = "resumes"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    skills = Column(String)
    experience = Column(String)
    education = Column(String)
