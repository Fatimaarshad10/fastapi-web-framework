from pydantic import BaseModel

class ResumeCreate(BaseModel):
    name: str
    skills: str
    experience: str
    education: str

class ResumeOut(ResumeCreate):
    id: int

    class Config:
        from_attributes = True
