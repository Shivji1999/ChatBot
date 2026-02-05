import os
from app.resume.generator import generate_structured_resume
from app.resume.pdf import generate_pdf

def build_resume(job_description: str, personal_info: str):
    resume = generate_structured_resume(job_description, personal_info)

    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)

    file_path = os.path.join(output_dir, "resume.pdf")
    generate_pdf(resume, file_path)

    return file_path
