from pypdf import PdfReader
from Backend.models import Experience

from Backend.models import Skill
from Backend.models import Project
from Backend.models import Certification
from Backend.models import Education
from Backend.agents.llm import llm
from Backend.models import Internship
from Backend.models import Achievement
from Backend.models import ContactInfo
import json
from Backend.models import (
    Profile,
    Skill,
    Project,
    Education,
    Internship,
    Achievement,
    InterviewResult
)

def analyze_resume(resume_text):

    response = llm.invoke(
        f"""
Analyze this resume:

{resume_text}

Extract all possible information accurately.

Return ONLY valid JSON.

Format:

{{
    "contact_info": {{
        "full_name": "",
        "email": "",
        "phone": "",
        "linkedin": "",
        "github": "",
        "portfolio": ""
    }},

    "summary": "",

    "skills": {{
        "languages": [],
        "frameworks": [],
        "databases": [],
        "tools": [],
        "soft_skills": []
    }},

    "projects": [
        {{
            "name": "",
            "description": "",
            "technologies": [],
            "github_link": ""
        }}
    ],

    "certifications": [
        {{
            "name": "",
            "issuer": "",
            "certificate_id": ""
        }}
    ],

    "education": {{
        "degree": "",
        "branch": "",
        "college": "",
        "cgpa": "",
        "graduation_year": ""
    }},

    "experiences": [
        {{
            "company": "",
            "role": "",
            "duration": "",
            "description": ""
        }}
    ],

    "internships": [
        {{
            "company": "",
            "role": "",
            "duration": ""
        }}
    ],

    "achievements": []
}}

Rules:
- Return ONLY valid JSON.
- Do not add explanations.
- Do not add markdown.
- If information is missing, return empty strings or empty arrays.
- Do NOT invent information.
- Do NOT guess information.
- Extract contact information if present.
- Extract professional summary if present.
- Categorize skills into languages, frameworks, databases, tools, and soft skills.
- Extract technologies used in projects.
- Extract GitHub links if present.
- Extract certification issuer and certificate ID if present.
- Extract CGPA and graduation year if present.
- Extract work experience if present.
- Extract internship duration if present.
- Do NOT create internships if none exist.
- Do NOT create certifications if none exist.
- Do NOT create achievements from education details.
- Only extract achievements explicitly mentioned in the resume.
- If no achievements exist, return: "achievements": []
- If no internships exist, return: "internships": []
- If no experiences exist, return: "experiences": []

Return only JSON.
"""
    )

    return response.content



def analyze_resume_strength(resume_text):

    response = llm.invoke(
        f"""
You are a senior technical recruiter with over 15 years of hiring experience.

Analyze the following resume objectively.

Resume:

{resume_text}

Evaluate the resume based on:

- Overall quality
- Trustworthiness
- Contact information completeness
- Education
- Technical skills
- Project quality
- Project complexity
- Experience
- Internship quality
- Certifications
- Achievements
- ATS compatibility
- Resume formatting
- Professional writing

Be strict.

Do not inflate scores.

A normal student resume should usually score between 60 and 80.

Only exceptional resumes should receive above 90.

Return ONLY valid JSON.

Format:

{{
    "overall_score": 0,
    "grade": "",
    "strengths": [],
    "weaknesses": [],
    "suggestions": []
}}

Rules:

- Return only JSON.
- No markdown.
- No explanations.
- No extra text.
- Maximum 5 strengths.
- Maximum 5 weaknesses.
- Maximum 5 suggestions.
"""
    )

    return response.content



def extract_text_from_pdf(pdf_path):

    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text

def save_skills(db, user_id, skills):

    db.query(Skill).filter(
        Skill.user_id == user_id
    ).delete()

    db.commit()

    skills = list(dict.fromkeys(skills))

    for skill in skills:

        new_skill = Skill(
            user_id=user_id,
            skill_name=skill,
            skill_level="Beginner"
        )

        db.add(new_skill)

    db.commit()


def save_projects(db, user_id, projects):

    db.query(Project).filter(
        Project.user_id == user_id
    ).delete()

    db.commit()

    for project in projects:

        new_project = Project(
            user_id=user_id,
            project_name=project.get("name", ""),
            project_description=project.get("description", ""),
            project_level="Beginner",
            project_link=project.get("github_link", "")
        )

        db.add(new_project)

    db.commit()

def save_certifications(db, user_id, certifications):

    db.query(Certification).filter(
        Certification.user_id == user_id
    ).delete()

    db.commit()

    for cert in certifications:

        new_cert = Certification(
            user_id=user_id,
            certification_name=cert.get("name", ""),
            issuer=cert.get("issuer", ""),
            certificate_id=cert.get("certificate_id", ""),
            certificate_link=""
        )

        db.add(new_cert)

    db.commit()




def save_education(db, user_id, education):

    existing_education = db.query(Education).filter(
        Education.user_id == user_id
    ).first()

    if existing_education:
        db.delete(existing_education)
        db.commit()

    new_education = Education(
        user_id=user_id,
        degree=education.get("degree", ""),
        branch=education.get("branch", ""),
        college=education.get("college", "")
    )

    db.add(new_education)
    db.commit() 



def save_internships(db, user_id, internships):

    db.query(Internship).filter(
        Internship.user_id == user_id
    ).delete()

    db.commit()

    for internship in internships:

        new_internship = Internship(
            user_id=user_id,
            company=internship.get("company", ""),
            role=internship.get("role", "")
        )

        db.add(new_internship)

    db.commit()


def save_achievements(db, user_id, achievements):

    db.query(Achievement).filter(
        Achievement.user_id == user_id
    ).delete()

    db.commit()

    for achievement in achievements:

        new_achievement = Achievement(
            user_id=user_id,
            achievement_text=achievement
        )

        db.add(new_achievement)

    db.commit()






def save_contact_info(
    db,
    user_id,
    contact_info
):

    contact = db.query(ContactInfo).filter(
        ContactInfo.user_id == user_id
    ).first()

    if contact:

        contact.full_name = contact_info.get("full_name", "")
        contact.email = contact_info.get("email", "")
        contact.phone = contact_info.get("phone", "")
        contact.linkedin = contact_info.get("linkedin", "")
        contact.github = contact_info.get("github", "")
        contact.portfolio = contact_info.get("portfolio", "")

    else:

        contact = ContactInfo(
            user_id=user_id,
            full_name=contact_info.get("full_name", ""),
            email=contact_info.get("email", ""),
            phone=contact_info.get("phone", ""),
            linkedin=contact_info.get("linkedin", ""),
            github=contact_info.get("github", ""),
            portfolio=contact_info.get("portfolio", "")
        )

        db.add(contact)

    db.commit()

def save_experiences(
    db,
    user_id,
    experiences
):

    db.query(Experience).filter(
        Experience.user_id == user_id
    ).delete()

    db.commit()

    for exp in experiences:

        new_experience = Experience(
            user_id=user_id,
            company=exp.get("company", ""),
            role=exp.get("role", ""),
            duration=exp.get("duration", ""),
            description=exp.get("description", "")
        )

        db.add(new_experience)

    db.commit()


def get_candidate_profile(
    db,
    user_id
):

    contact_info = db.query(ContactInfo).filter(
        ContactInfo.user_id == user_id
    ).first()

    profile = db.query(Profile).filter(
        Profile.user_id == user_id
    ).first()

    education = db.query(Education).filter(
        Education.user_id == user_id
    ).first()

    skills = db.query(Skill).filter(
        Skill.user_id == user_id
    ).all()

    projects = db.query(Project).filter(
        Project.user_id == user_id
    ).all()

    experiences = db.query(Experience).filter(
        Experience.user_id == user_id
    ).all()

    internships = db.query(Internship).filter(
        Internship.user_id == user_id
    ).all()

    certifications = db.query(Certification).filter(
        Certification.user_id == user_id
    ).all()

    achievements = db.query(Achievement).filter(
        Achievement.user_id == user_id
    ).all()

    interview = db.query(InterviewResult).filter(
        InterviewResult.user_id == user_id
    ).order_by(
        InterviewResult.id.desc()
    ).first()

    return {
        "contact_info": contact_info,
        "profile": profile,
        "education": education,
        "skills": skills,
        "projects": projects,
        "experiences": experiences,
        "internships": internships,
        "certifications": certifications,
        "achievements": achievements,
        "latest_interview": interview
    }





from Backend.models import ResumeScore


def save_resume_score(
    db,
    user_id,
    resume_score
):

    old_score = db.query(ResumeScore).filter(
        ResumeScore.user_id == user_id
    ).first()

    if old_score:
        db.delete(old_score)
        db.commit()

    new_score = ResumeScore(
        user_id=user_id,
        overall_score=resume_score["overall_score"],
        grade=resume_score["grade"],
        strengths=json.dumps(
            resume_score["strengths"]
        ),
        weaknesses=json.dumps(
            resume_score["weaknesses"]
        ),
        suggestions=json.dumps(
            resume_score["suggestions"]
        )
    )

    db.add(new_score)
    db.commit()