import fitz
import json

from Backend.agents.llm import llm
from Backend.recruiter.recruiter_models import Job


def extract_document_text(pdf_path):

    doc = fitz.open(pdf_path)

    text = ""

    for page in doc:
        text += page.get_text()

    return text


def analyze_hiring_document(pdf_path):

    document_text = extract_document_text(pdf_path)

    prompt = f"""
    You are an expert recruitment assistant.

    Analyze the uploaded document carefully.

    First determine whether this document is actually a hiring document,
    internship requirement, recruitment notice, job description,
    hiring circular, or employment opportunity document.

    If it is not a hiring document, return:

    {{
        "is_hiring_document": false,
        "reason": "Document is not related to hiring"
    }}

    If it is a hiring document, return ONLY valid JSON in the following format:

    {{
        "is_hiring_document": true,
        "company_name": "",
        "job_title": "",
        "job_type": "",
        "work_mode": "",
        "location": "",
        "skills": "",
        "description": "",
        "stipend": "",
        "eligibility": "",
        "duration": "",
        "application_deadline": ""
    }}

    Rules:
    - Return only JSON.
    - Do not add explanations.
    - Do not add markdown.
    - Do not use ```json blocks.
    - Extract as much information as possible.
    - If information is missing, use an empty string.

    Document:

    {document_text}
    """

    response = llm.invoke(prompt)

    content = response.content.strip()

    if "```json" in content:
        content = content.replace("```json", "")
        content = content.replace("```", "")
        content = content.strip()

    return json.loads(content)







def create_job_from_document(
    db,
    recruiter_id,
    extracted_data,
    document_path
):

    job = Job(
        recruiter_id=recruiter_id,
        title=extracted_data["job_title"],
        job_type=extracted_data["job_type"],
        work_mode=extracted_data["work_mode"],
        location=extracted_data["location"],
        skills=extracted_data["skills"],
        description=extracted_data["description"],
        official_document=document_path,
        creation_method="ai_document"
    )

    db.add(job)
    db.commit()
    db.refresh(job)

    return job