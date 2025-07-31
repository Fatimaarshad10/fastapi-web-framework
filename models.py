# Object relation mapping 

from sqlalchemy import Boolean , Column , ForeignKey , Integer , String
from database import Base

class Questions(Base):
    __tablename__ = 'questions'
    id = Column(Integer , index=True , primary_key=True)
    question_text = Column(String, index=True)

class Choices(Base):
    __tablename__ = 'choices'
    id = Column(Integer , index=True , primary_key=True)
    choice_text = Column(String, index=True)
    is_correct = Column(Boolean , default=False)
    question_id = Column(Integer , ForeignKey('questions.id'))