from fastapi import APIRouter
from pydantic import BaseModel
from app.resume.service import build_resume

router = APIRouter()

class ResumeRequest(BaseModel):
    job_description: str
    personal_info: str

@router.post("/resume")
def generate_resume(req: ResumeRequest):
    path = build_resume(req.job_description, req.personal_info)
    return {"pdf": path}
