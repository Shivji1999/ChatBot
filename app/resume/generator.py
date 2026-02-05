import json
from app.llm.client import call_llm
from app.llm.prompts import RESUME_PROMPT
from app.resume.schema import ResumeSchema

def generate_structured_resume(job_description: str, personal_info: str) -> ResumeSchema:
    prompt = RESUME_PROMPT.format(
        job_description=job_description,
        personal_info=personal_info,
        schema=ResumeSchema.model_json_schema()
    )

    raw_output = call_llm(prompt)

    data = json.loads(raw_output)
    return ResumeSchema(**data)
