from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from app.resume.schema import ResumeSchema

def generate_pdf(resume: ResumeSchema, file_path: str):
    c = canvas.Canvas(file_path, pagesize=A4)
    y = 800

    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, resume.name)
    y -= 20

    c.setFont("Helvetica", 11)
    c.drawString(50, y, resume.title)
    y -= 30

    c.drawString(50, y, resume.summary)
    y -= 40

    c.drawString(50, y, "Skills:")
    y -= 20
    c.drawString(60, y, ", ".join(resume.skills))
    y -= 30

    for exp in resume.experience:
        c.drawString(50, y, f"{exp.role} - {exp.company}")
        y -= 20
        for b in exp.bullets:
            c.drawString(60, y, f"- {b}")
            y -= 15

    c.save()
