
from pathlib import Path
from docx import Document
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

RESUME_DIR = Path("resumes")
RESUME_DIR.mkdir(parents=True, exist_ok=True)


# Sample resume data
resumes = [
    {
        "name": "John Doe",
        "email": "john@example.com",
        "skills": "Python, Java, SQL",
        "experience": "2 years in Python development.",
        "format": "txt"
    },
    {
        "name": "Sarah Smith",
        "email": "sarah@example.com",
        "skills": "Java, Spring Boot, Microservices",
        "experience": "3 years in Java backend development.",
        "format": "txt"
    },
    {
        "name": "Rahul Kumar",
        "email": "rahul@example.com",
        "skills": "Python, Django, MySQL",
        "experience": "2 years in web application development.",
        "format": "docx"
    },
    {
        "name": "Priya Sharma",
        "email": "priya@example.com",
        "skills": "Java, React, SQL",
        "experience": "4 years in full-stack development.",
        "format": "docx"
    },
    {
        "name": "Alex Wilson",
        "email": "alex@example.com",
        "skills": "Python, AWS, Docker",
        "experience": "3 years in cloud and Python development.",
        "format": "pdf"
    },
    {
        "name": "David Miller",
        "email": "david@example.com",
        "skills": "Java, Spring Boot, AWS",
        "experience": "5 years in enterprise application development.",
        "format": "pdf"
    }
]


def create_txt_resume(data):
    filepath = RESUME_DIR / (
            data["name"].lower().replace(" ", "_") + ".txt"
    )

    content = f"""
Name: {data['name']}
Email: {data['email']}

Skills:
{data['skills']}

Experience:
{data['experience']}

Education:
Bachelor of Technology
"""

    filepath.write_text(content, encoding="utf-8")
    print(f"Created: {filepath}")


def create_docx_resume(data):
    filepath = RESUME_DIR / (
            data["name"].lower().replace(" ", "_") + ".docx"
    )

    document = Document()

    document.add_heading(data["name"], 0)
    document.add_paragraph(f"Email: {data['email']}")

    document.add_heading("Skills", level=1)
    document.add_paragraph(data["skills"])

    document.add_heading("Experience", level=1)
    document.add_paragraph(data["experience"])

    document.add_heading("Education", level=1)
    document.add_paragraph("Bachelor of Technology")

    document.save(filepath)
    print(f"Created: {filepath}")


def create_pdf_resume(data):
    filepath = RESUME_DIR / (
            data["name"].lower().replace(" ", "_") + ".pdf"
    )

    pdf = canvas.Canvas(str(filepath), pagesize=A4)

    width, height = A4
    y = height - 60

    lines = [
        data["name"],
        "",
        f"Email: {data['email']}",
        "",
        "Skills:",
        data["skills"],
        "",
        "Experience:",
        data["experience"],
        "",
        "Education:",
        "Bachelor of Technology"
    ]

    for line in lines:
        pdf.drawString(50, y, line)
        y -= 25

    pdf.save()
    print(f"Created: {filepath}")


# Generate all six resumes
for resume in resumes:

    if resume["format"] == "txt":
        create_txt_resume(resume)

    elif resume["format"] == "docx":
        create_docx_resume(resume)

    elif resume["format"] == "pdf":
        create_pdf_resume(resume)


print("\nAll 6 sample resumes created successfully!")
