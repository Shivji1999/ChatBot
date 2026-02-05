from pydantic import BaseModel
from typing import List

class Experience(BaseModel):
    company: str
    role: str
    duration: str
    bullets: List[str]

class Education(BaseModel):
    degree: str
    institute: str
    year: str

class ResumeSchema(BaseModel):
    name: str
    title: str
    summary: str
    skills: List[str]
    experience: List[Experience]
    education: List[Education]
