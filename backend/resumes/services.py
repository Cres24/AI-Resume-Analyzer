
import fitz
from docx import Document
from io import BytesIO
from ai_engine.resume_extractor import extract_resume_information
from .models import ResumeProfile


def extract_pdf_text(file_content):
    extracted_text = []

    with fitz.open(stream=file_content, filetype="pdf") as pdf:
        for page in pdf:
            page_text = page.get_text("text")

            if page_text.strip():
                extracted_text.append(page_text)

    return "\n".join(extracted_text).strip()


def extract_docx_text(file_content):
    document = Document(BytesIO(file_content))
    extracted_text = []

    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            extracted_text.append(paragraph.text)

    for table in document.tables:
        for row in table.rows:
            row_text = [
                cell.text.strip()
                for cell in row.cells
                if cell.text.strip()
            ]

            if row_text:
                extracted_text.append(" | ".join(row_text))

    return "\n".join(extracted_text).strip()


def extract_resume_text(uploaded_file, file_type):
    uploaded_file.seek(0)
    file_content = uploaded_file.read()
    uploaded_file.seek(0)

    if file_type == "pdf":
        return extract_pdf_text(file_content)

    elif file_type == "docx":
        return extract_docx_text(file_content)

    raise ValueError("Unsupported resume file format.")

def extract_and_save_resume_profile(resume):
    """
    Extract structured information from an uploaded resume
    using Gemini and save it in ResumeProfile.
    """

    if not resume.extracted_text:
        raise ValueError("No text was extracted from this resume.")

    # Extract structured information using Gemini
    extracted_data = extract_resume_information(
        resume.extracted_text
    )

    # Create or update the resume profile
    profile, created = ResumeProfile.objects.update_or_create(
        resume=resume,
        defaults={
            "full_name": extracted_data.get("full_name", ""),
            "email": extracted_data.get("email", ""),
            "phone": extracted_data.get("phone", ""),
            "professional_summary": extracted_data.get(
                "professional_summary", ""
            ),
            "skills": extracted_data.get("skills", []),
            "education": extracted_data.get("education", []),
            "experience": extracted_data.get("experience", []),
            "projects": extracted_data.get("projects", []),
            "certifications": extracted_data.get(
                "certifications", []
            ),
        }
    )

    return profile