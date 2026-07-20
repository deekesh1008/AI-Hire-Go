# Standard library
import os
import json
import shutil
import random
from fastapi.middleware.cors import CORSMiddleware

# FastAPI
from fastapi import (
    FastAPI,
    Depends,
    File,
    UploadFile,
    Form,
    Header,
    HTTPException
)
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

# Database
from sqlalchemy.orm import Session
from Backend.database import engine, SessionLocal

# Security
from Backend.security import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
    get_current_user,
    get_current_refresh_user
)

# Email
from Backend.email_service import send_email

# Models
from Backend.models import (
    ContactInfo,
    Experience,
    User,
    Profile,
    Skill,
    Project,
    Certification,
    Resume,
    Education,
    Internship,
    Achievement,
    InterviewResult,
    Admin,
    ResumeScore,
    RecommendedJob,
)

# Schemas
from Backend.schemas import (
    UserCreate,
    UserLogin,
    ProfileCreate,
    CompleteProfileUpdate,
    SkillCreate,
    ProjectCreate,
    CertificationCreate,
    ResumeCreate,
    ResumeInput,
    JobMatchRequest,
    InterviewRequest,
    StartInterviewRequest,
    EvaluateAnswerRequest,
    InterviewResultRequest,
    SkillGapRequest,
    ForgotPasswordRequest,
    VerifyOTPRequest,
    ResetPasswordRequest,
    AdminLogin
)

# AI agents
from Backend.agents.job_role_agent import recommend_roles
from Backend.agents.job_match_agent import match_job
from Backend.agents.employability_agent import calculate_score
from Backend.agents.skill_gap_agent import find_missing_skills
from Backend.agents.roadmap_agent import generate_roadmap
from Backend.agents.job_role_agent import (
    recommend_jobs,
    save_recommended_jobs,
)


from Backend.agents.profile_agent import (
    save_user,
    save_contact_info as update_contact_info,
    save_profile,
    save_skills as update_skills,
    save_projects as update_projects,
    save_experiences as update_experiences,
    save_internships as update_internships,
    save_certifications as update_certifications,
    save_achievements as update_achievements
)

# Interview agents
from Backend.agents.interview_agent import (
    extract_interview_topics,
    generate_interview_questions,
    evaluate_answer,
    generate_interview_result
)

# Resume agents
from Backend.agents.resume_agent import (
    analyze_resume,
    extract_text_from_pdf,
    save_contact_info,
    save_skills,
    save_projects,
    save_certifications,
    save_education,
    save_internships,
    save_achievements,
    save_experiences,
    analyze_resume_strength,
    save_resume_score,
)

# Recruiter models
from Backend.recruiter.recruiter_models import (
    Job,
    JobApplication,
    SavedJob
)

# Recruiter schemas
from Backend.recruiter.recruiter_schemas import (
    RecruiterRegister,
    RecruiterLogin,
    CompanyVerificationCreate,
    JobCreate,
    JobUpdate,
    JobApplicationCreate,
    UpdateApplicationStatus,
    ScheduleInterview,
    SaveJobRequest
)

# Recruiter services
from Backend.recruiter.recruiter_agent import (
    create_recruiter,
    recruiter_login,
    approve_recruiter,
    create_company_verification,
    create_job,
    apply_job,
    update_application_status,
    get_candidate_profile,
    get_dashboard_stats,
    get_job_details,
    get_recruiter_profile,
    update_job,
    change_job_status,
    delete_job,
    get_candidate_resume,
    search_applicants,
    schedule_interview,
    get_candidate_interviews,
    get_candidate_dashboard,
    get_candidate_applications
)

# Document AI
from Backend.recruiter.document_agent import (
    analyze_hiring_document,
    create_job_from_document
)




def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

security = HTTPBearer(auto_error=False)

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
@app.get("/")
def home():
    return {"message": "AI-Hire-Go Backend Running"}


@app.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    new_user = User(
        full_name=user.full_name,
        email=user.email,
        password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()

    return {"message": "User registered successfully"}


@app.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):

    db_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not db_user:
        return {
            "message": "User not found"
        }

    if not verify_password(
        user.password,
        db_user.password
    ):
        return {
            "message": "Invalid password"
        }

    payload = {
        "user_id": db_user.id,
        "email": db_user.email,
        "role": "candidate"
    }

    access_token = create_access_token(payload)

    refresh_token = create_refresh_token(payload)

    return {
        "message": "Login successful",
        "user_id": db_user.id,
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }
@app.post(
    "/profile",
    dependencies=[Depends(security)]
)
def create_profile(
    profile: CompleteProfileUpdate,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    save_user(
        db=db,
        user_id=user_id,
        data=profile
    )

    update_contact_info(
        db=db,
        user_id=user_id,
        data=profile
    )

    save_profile(
        db=db,
        user_id=user_id,
        data=profile
    )

    update_skills(
        db=db,
        user_id=user_id,
        skills=profile.skills
    )

    update_projects(
        db=db,
        user_id=user_id,
        projects=profile.projects
    )

    update_experiences(
        db=db,
        user_id=user_id,
        experiences=profile.experiences
    )

    update_internships(
        db=db,
        user_id=user_id,
        internships=profile.internships
    )

    update_certifications(
        db=db,
        user_id=user_id,
        certifications=profile.certifications
    )

    update_achievements(
        db=db,
        user_id=user_id,
        achievements=profile.achievements
    )

    db.commit()

    return {
        "success": True,
        "message": "Profile updated successfully"
    }


@app.post(
    "/projects",
    dependencies=[Depends(security)]
)
def create_project(
    project: ProjectCreate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    new_project = Project(
        user_id=user_id,
        project_name=project.project_name,
        project_description=project.project_description,
        project_level=project.project_level,
        project_link=project.project_link
    )

    db.add(new_project)
    db.commit()

    return {
        "message": "Project added successfully"
    }



@app.post(
    "/certifications",
    dependencies=[Depends(security)]
)
def create_certification(
    certification: CertificationCreate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    new_certification = Certification(
        user_id=user_id,
        certification_name=certification.certification_name,
        issuer=certification.issuer,
        certificate_id=certification.certificate_id,
        certificate_link=certification.certificate_link
    )

    db.add(new_certification)
    db.commit()

    return {
        "message": "Certification added successfully"
    }


@app.post(
    "/resumes",
    dependencies=[Depends(security)]
)
def upload_resume(
    file: UploadFile = File(...),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer
        )

    resume_text = extract_text_from_pdf(
        file_path
    )

    analysis_result = analyze_resume(
        resume_text
    )

    resume_strength = analyze_resume_strength(
    resume_text
    )
    
    analysis_result = analysis_result.replace(
        "```json",
        ""
    )

    analysis_result = analysis_result.replace(
        "```",
        ""
    )

    analysis_result = analysis_result.strip()

    resume_strength = resume_strength.replace(
    "```json",
    ""
    )

    resume_strength = resume_strength.replace(
    "```",
    ""
    )

    resume_strength = resume_strength.strip()

    print("=" * 60)
    print("LLM RESPONSE")
    print("=" * 60)
    print(analysis_result)
    print("=" * 60)

    try:
        data = json.loads(analysis_result)
        resume_strength = json.loads(
        resume_strength
    )

    except Exception as e:

    
        print("JSON Decode Error:", e)

        return {
            "success": False,
            "message": "LLM returned invalid JSON.",
            "llm_response": analysis_result
        }

    print(data)

    db.query(ContactInfo).filter(
    ContactInfo.user_id == user_id
    ).delete()

    db.query(Profile).filter(
    Profile.user_id == user_id
    ).delete()

    db.query(Education).filter(
    Education.user_id == user_id
    ).delete()

    db.query(Experience).filter(
    Experience.user_id == user_id
    ).delete()

    db.query(Internship).filter(
    Internship.user_id == user_id
    ).delete()

    db.query(Skill).filter(
    Skill.user_id == user_id
    ).delete()

    db.query(Project).filter(
    Project.user_id == user_id
    ).delete()

    db.query(Certification).filter(
    Certification.user_id == user_id
    ).delete()

    db.query(Achievement).filter(
    Achievement.user_id == user_id
    ).delete()

    db.query(Resume).filter(
    Resume.user_id == user_id
    ).delete()

    db.commit()

    save_experiences(
        db=db,
        user_id=user_id,
        experiences=data["experiences"]
    )

    save_contact_info(
        db=db,
        user_id=user_id,
        contact_info=data["contact_info"]
    )

    save_skills(
        db=db,
        user_id=user_id,
        skills=data["skills"]
    )

    save_projects(
        db=db,
        user_id=user_id,
        projects=data["projects"]
    )

    save_certifications(
        db=db,
        user_id=user_id,
        certifications=data["certifications"]
    )

    save_education(
        db=db,
        user_id=user_id,
        education=data["education"]
    )

    save_internships(
        db=db,
        user_id=user_id,
        internships=data["internships"]
    )

    save_achievements(
        db=db,
        user_id=user_id,
        achievements=data["achievements"]
    )

    save_resume_score(
    db=db,
    user_id=user_id,
    resume_score=resume_strength
)
    
    recommended_jobs = recommend_jobs(
    skills=data["skills"],
    projects=data["projects"],
    certifications=data["certifications"],
    education=data["education"],
    experiences=data["experiences"],
    internships=data["internships"],
    achievements=data["achievements"],
)

    recommended_jobs = recommended_jobs.replace(
        "```json",
        ""
    )

    recommended_jobs = recommended_jobs.replace(
        "```",
        ""
)

    recommended_jobs = recommended_jobs.strip()

    recommended_jobs = json.loads(
        recommended_jobs
)

    save_recommended_jobs(
        db=db,
        user_id=user_id,
        recommendations=recommended_jobs
)

    old_resume = db.query(Resume).filter(
        Resume.user_id == user_id
    ).first()

    if old_resume:
        db.delete(old_resume)
        db.commit()

    new_resume = Resume(
        user_id=user_id,
        resume_name=file.filename,
        resume_path=file_path
    )

    db.add(new_resume)
    db.commit()

    return {
    "success": True,
    "message": "Resume uploaded successfully",
    "file_path": file_path,
    "analysis": data,
    "resume_score": resume_strength
}





@app.get(
    "/profile",
    dependencies=[Depends(security)]
)
def profile(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        return {
            "message": "User not found"
        }

    profile = db.query(Profile).filter(
        Profile.user_id == user_id
    ).first()

    contact_info = db.query(ContactInfo).filter(
        ContactInfo.user_id == user_id
    ).first()

    education = db.query(Education).filter(
        Education.user_id == user_id
    ).all()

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

    resume = db.query(Resume).filter(
        Resume.user_id == user_id
    ).first()

    return {

        "user": {
            "id": user.id,
            "name": user.full_name,
            "email": user.email
        },

        "profile": {
            "college": profile.college if profile else "",
            "branch": profile.branch if profile else "",
            "graduation_year": profile.graduation_year if profile else None,
            "cgpa": profile.cgpa if profile else None
        },

        "contact_info": {
            "full_name": contact_info.full_name if contact_info else "",
            "email": contact_info.email if contact_info else "",
            "phone": contact_info.phone if contact_info else "",
            "linkedin": contact_info.linkedin if contact_info else "",
            "github": contact_info.github if contact_info else "",
            "portfolio": contact_info.portfolio if contact_info else ""
        },

        "education": [
            {
                "degree": edu.degree,
                "branch": edu.branch,
                "college": edu.college
            }
            for edu in education
        ],

        "skills": [
            {
                "skill_name": skill.skill_name,
                "skill_level": skill.skill_level
            }
            for skill in skills
        ],

        "projects": [
            {
                "project_name": project.project_name,
                "project_description": project.project_description,
                "project_level": project.project_level,
                "project_link": project.project_link
            }
            for project in projects
        ],

        "experiences": [
            {
                "company": exp.company,
                "role": exp.role,
                "duration": exp.duration,
                "description": exp.description
            }
            for exp in experiences
        ],

        "internships": [
            {
                "company": internship.company,
                "role": internship.role
            }
            for internship in internships
        ],

        "certifications": [
            {
                "certification_name": cert.certification_name,
                "issuer": cert.issuer,
                "certificate_id": cert.certificate_id,
                "certificate_link": cert.certificate_link
            }
            for cert in certifications
        ],

        "achievements": [
            achievement.achievement_text
            for achievement in achievements
        ],

        "resume": {
            "resume_name": resume.resume_name if resume else "",
            "resume_path": resume.resume_path if resume else ""
        }

    }



@app.get(
    "/student",
    dependencies=[Depends(security)]
)
def get_student(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        return {
            "message": "User not found"
        }

    return {
        "id": user.id,
        "name": user.full_name,
        "email": user.email
    }




@app.get(
    "/dashboard",
    dependencies=[Depends(security)]
)
def get_dashboard(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    user = db.query(User).filter(User.id == user_id).first()
    profile = db.query(Profile).filter(Profile.user_id == user_id).first()
    skills = db.query(Skill).filter(Skill.user_id == user_id).all()
    projects = db.query(Project).filter(Project.user_id == user_id).all()

    return {
        "user": user.full_name if user else None,
        "profile": profile.branch if profile else None,
        "skills_count": len(skills),
        "projects_count": len(projects)
    }


@app.get(
    "/dashboard-full",
    dependencies=[Depends(security)]
)
def get_full_dashboard(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    user = db.query(User).filter(User.id == user_id).first()
    profile = db.query(Profile).filter(Profile.user_id == user_id).first()
    skills = db.query(Skill).filter(Skill.user_id == user_id).all()
    projects = db.query(Project).filter(Project.user_id == user_id).all()
    certifications = db.query(Certification).filter(Certification.user_id == user_id).all()
    resumes = db.query(Resume).filter(Resume.user_id == user_id).all()

    return {
        "user": user,
        "profile": profile,
        "skills": skills,
        "projects": projects,
        "certifications": certifications,
        "resumes": resumes
    }


@app.get(
    "/employability-score",
    dependencies=[Depends(security)]
)
def employability_score(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    profile = db.query(Profile).filter(Profile.user_id == user_id).first()
    skills = db.query(Skill).filter(Skill.user_id == user_id).all()
    projects = db.query(Project).filter(Project.user_id == user_id).all()
    certifications = db.query(Certification).filter(Certification.user_id == user_id).all()
    resumes = db.query(Resume).filter(Resume.user_id == user_id).all()

    education = db.query(Education).filter(
        Education.user_id == user_id
    ).first()

    internships = db.query(Internship).filter(
        Internship.user_id == user_id
    ).all()

    achievements = db.query(Achievement).filter(
        Achievement.user_id == user_id
    ).all()

    result = calculate_score(
        profile,
        skills,
        projects,
        certifications,
        resumes,
        education,
        internships,
        achievements,
    )

    return {
        "user_id": user_id,
        "employability": result
    }


@app.get(
    "/skill-gap",
    dependencies=[Depends(security)]
)
def skill_gap(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    skills = db.query(Skill).filter(
        Skill.user_id == user_id
    ).all()

    student_skills = []

    for skill in skills:
        student_skills.append(skill.skill_name)

    missing_skills = find_missing_skills(student_skills)

    return {
        "user_id": user_id,
        "missing_skills": missing_skills
    }

@app.get(
    "/roadmap",
    dependencies=[Depends(security)]
)
def roadmap(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    skills = db.query(Skill).filter(
        Skill.user_id == user_id
    ).all()

    student_skills = []

    for skill in skills:
        student_skills.append(skill.skill_name)

    target_role = "Python Developer"

    missing_skills = find_missing_skills(
        student_skills,
        target_role
    )

    roadmap_steps = generate_roadmap(
    missing_skills["missing_skills"]
)

    return {
        "user_id": user_id,
        "roadmap": roadmap_steps
    }




@app.post("/analyze-resume")
def analyze_resume_api(data: ResumeInput):

    result = analyze_resume(data.resume_text)

    return {
        "analysis": result
    } 






@app.get(
    "/recommended-roles",
    dependencies=[Depends(security)]
)
def recommended_roles(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    skills = db.query(Skill).filter(
        Skill.user_id == user_id
    ).all()

    projects = db.query(Project).filter(
        Project.user_id == user_id
    ).all()

    education = db.query(Education).filter(
        Education.user_id == user_id
    ).first()

    roles = recommend_roles(
        skills,
        projects,
        education
    )

    return {
        "user_id": user_id,
        "recommended_roles": roles
    }


@app.post(
    "/job-match",
    dependencies=[Depends(security)]
)
def job_match(
    data: JobMatchRequest,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    skills = db.query(Skill).filter(
        Skill.user_id == user_id
    ).all()

    projects = db.query(Project).filter(
        Project.user_id == user_id
    ).all()

    certifications = db.query(Certification).filter(
        Certification.user_id == user_id
    ).all()

    education = db.query(Education).filter(
        Education.user_id == user_id
    ).first()

    internships = db.query(Internship).filter(
        Internship.user_id == user_id
    ).all()

    achievements = db.query(Achievement).filter(
        Achievement.user_id == user_id
    ).all()

    result = match_job(
        skills,
        projects,
        certifications,
        education,
        internships,
        achievements,
        data.job_description
    )

    import json

    result = result.replace("```json", "")
    result = result.replace("```", "")
    result = result.strip()

    result = json.loads(result)

    exact_matches = result.get("exact_matches", [])
    partial_matches = result.get("partial_matches", [])
    missing_skills = result.get("missing_skills", [])

    total_skills = (
        len(exact_matches)
        + len(partial_matches)
        + len(missing_skills)
    )

    if total_skills > 0:

        score = (
            (len(exact_matches) * 1.0)
            + (len(partial_matches) * 0.6)
        ) / total_skills

        score = round(score * 100)

    else:
        score = 0

    if score >= 80:
        decision = "Strong Apply"
        should_apply = True

    elif score >= 65:
        decision = "Apply"
        should_apply = True

    elif score >= 50:
        decision = "Stretch Apply"
        should_apply = True

    else:
        decision = "Learn First"
        should_apply = False

    result["match_score"] = score
    result["decision"] = decision
    result["should_apply"] = should_apply

    return {
        "user_id": user_id,
        "job_match": result
    }








@app.post("/interview-topics")
def interview_topics(data: InterviewRequest):

    result = extract_interview_topics(
        data.job_description
    )

    result = result.replace("```json", "")
    result = result.replace("```", "")
    result = result.strip()

    result = json.loads(result)

    return result






@app.post("/start-interview")
def start_interview(data: StartInterviewRequest):

    topics = extract_interview_topics(
        data.job_description
    )

    topics = topics.replace("```json", "")
    topics = topics.replace("```", "")
    topics = topics.strip()

    topics = json.loads(topics)

    questions = generate_interview_questions(
        data.job_description,
        topics
    )

    questions = questions.replace("```json", "")
    questions = questions.replace("```", "")
    questions = questions.strip()

    questions



@app.post("/evaluate-answer")
def evaluate_answer_api(
    data: EvaluateAnswerRequest
):

    result = evaluate_answer(
        data.question,
        data.answer,
        data.skill,
        data.level
    )

    result = result.replace("```json", "")
    result = result.replace("```", "")
    result = result.strip()

    import json

    result = json.loads(result)

    return result


@app.post(
    "/interview-result",
    dependencies=[Depends(security)]
)
def interview_result(
    data: InterviewResultRequest,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    result = generate_interview_result(
        data.evaluations
    )

    new_result = InterviewResult(
        user_id=user_id,
        average_score=result["average_score"],
        verdict=result["verdict"],
        overall_performance=result["overall_performance"],
        strongest_areas=", ".join(
            result["strongest_areas"]
        ),
        weakest_areas=", ".join(
            result["weakest_areas"]
        )
    )

    db.add(new_result)
    db.commit()

    return result





@app.get(
    "/interview-history",
    dependencies=[Depends(security)]
)
def interview_history(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    results = db.query(
        InterviewResult
    ).filter(
        InterviewResult.user_id == user_id
    ).all()

    return results




@app.get(
    "/interview-analytics",
    dependencies=[Depends(security)]
)
def interview_analytics(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    results = db.query(
        InterviewResult
    ).filter(
        InterviewResult.user_id == user_id
    ).all()

    if not results:
        return {
            "message": "No interview records found"
        }

    scores = [
        result.average_score
        for result in results
    ]

    latest_score = scores[-1]

    best_score = max(scores)

    average_score = round(
        sum(scores) / len(scores),
        2
    )

    return {
        "total_interviews": len(results),
        "latest_score": latest_score,
        "best_score": best_score,
        "average_score": average_score
    }




@app.post("/skill-gap")
def skill_gap(
    data: SkillGapRequest,
    db: Session = Depends(get_db)
):

    skills = db.query(Skill).filter(
        Skill.user_id == data.user_id
    ).all()

    student_skills = []

    for skill in skills:
        student_skills.append(
            skill.skill_name
        )

    result = find_missing_skills(
        student_skills,
        data.target_role
    )

    return {
        "user_id": data.user_id,
        "target_role": data.target_role,
        "analysis": result
    }





@app.post("/recruiter/register")
def recruiter_register(
    data: RecruiterRegister,
    db: Session = Depends(get_db)
):

    recruiter = create_recruiter(
        db=db,
        data=data,
        hashed_password=data.password
    )

    return {
        "message": "Recruiter registered successfully",
        "recruiter_id": recruiter.id
    }





@app.post(
    "/recruiter/company-verification",
    dependencies=[Depends(security)]
)
def company_verification(
    data: CompanyVerificationCreate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    recruiter_id = current_user["recruiter_id"]

    data.recruiter_id = recruiter_id

    if not (data.gst_number or data.pan_number):
        return {
            "error": "GST or PAN is required"
        }

    if not (data.website_url or data.linkedin_page):
        return {
            "error": "Website or LinkedIn page is required"
        }

    verification = create_company_verification(
        db=db,
        data=data
    )

    return {
        "message": "Verification request submitted",
        "verification_id": verification.id,
        "status": verification.verification_status
    }









@app.post(
    "/recruiter/create-job",
    dependencies=[Depends(security)]
)
def recruiter_create_job(
    data: JobCreate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    recruiter_id = current_user["recruiter_id"]

    recruiter = db.query(Recruiter).filter(
        Recruiter.id == recruiter_id
    ).first()

    if not recruiter:
        return {
            "message": "Recruiter not found"
        }

    if recruiter.is_verified is False:
        return {
            "message": "Company verification pending. You cannot create jobs."
        }

    data.recruiter_id = recruiter_id

    job = create_job(
        db=db,
        data=data
    )

    return {
        "message": "Job created successfully",
        "job_id": job.id
    }




@app.get(
    "/recruiter/jobs",
    dependencies=[Depends(security)]
)
def get_recruiter_jobs(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    recruiter_id = current_user["recruiter_id"]

    jobs = db.query(Job).filter(
        Job.recruiter_id == recruiter_id
    ).all()

    return jobs

@app.get("/jobs")
def get_all_jobs(
    title: str = None,
    location: str = None,
    work_mode: str = None,
    job_type: str = None,
    skills: str = None,
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db)
):

    query = db.query(Job).filter(
        Job.status == "Open",
        Job.expiry_date > datetime.utcnow()
    )

    if title:
        query = query.filter(
            Job.title.ilike(f"%{title}%")
        )

    if location:
        query = query.filter(
            Job.location.ilike(f"%{location}%")
        )

    if work_mode:
        query = query.filter(
            Job.work_mode == work_mode
        )

    if job_type:
        query = query.filter(
            Job.job_type == job_type
        )

    if skills:
        query = query.filter(
            Job.skills.ilike(f"%{skills}%")
        )

    total_jobs = query.count()

    jobs = query.order_by(
    Job.created_at.desc()
    ).offset(
    (page - 1) * limit
    ).limit(limit).all()

    return {
        "page": page,
        "limit": limit,
        "total_jobs": total_jobs,
        "jobs": jobs
    }



@app.get(
    "/recruiter/job-applicants/{job_id}",
    dependencies=[Depends(security)]
)
def get_job_applicants(
    job_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    recruiter_id = current_user["recruiter_id"]

    applicants = db.query(JobApplication).filter(
        JobApplication.job_id == job_id
    ).all()

    return applicants






@app.put(
    "/recruiter/update-application-status",
    dependencies=[Depends(security)]
)
def recruiter_update_application_status(
    data: UpdateApplicationStatus,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    recruiter_id = current_user["recruiter_id"]

    application = update_application_status(
        db=db,
        data=data
    )

    if application is None:
        return {
            "message": "Application not found"
        }

    return {
        "message": "Status updated successfully",
        "application_id": application.id,
        "status": application.application_status
    }






@app.get(
    "/my-applications",
    dependencies=[Depends(security)]
)
def get_my_applications(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    applications = db.query(JobApplication).filter(
        JobApplication.user_id == user_id
    ).all()

    return applications






@app.get(
    "/recruiter/applicant-profile/{user_id}",
    dependencies=[Depends(security)]
)
def recruiter_applicant_profile(
    user_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    profile = db.query(Profile).filter(
        Profile.user_id == user_id
    ).first()

    skills = db.query(Skill).filter(
        Skill.user_id == user_id
    ).all()

    projects = db.query(Project).filter(
        Project.user_id == user_id
    ).all()

    return {
        "profile": profile,
        "skills": skills,
        "projects": projects
    }





@app.get(
    "/recruiter/dashboard",
    dependencies=[Depends(security)]
)
def recruiter_dashboard(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    recruiter_id = current_user["recruiter_id"]

    stats = get_dashboard_stats(
        db,
        recruiter_id
    )

    jobs = db.query(Job).filter(
        Job.recruiter_id == recruiter_id
    ).all()

    return {
        "dashboard": stats,
        "jobs": jobs
    }




@app.get(
    "/recruiter/job-details/{job_id}",
    dependencies=[Depends(security)]
)
def recruiter_job_details(
    job_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    recruiter_id = current_user["recruiter_id"]

    job = get_job_details(
        db,
        job_id
    )

    return job



@app.post("/recruiter/login")
def login_recruiter(
    data: RecruiterLogin,
    db: Session = Depends(get_db)
):

    recruiter = recruiter_login(
        db=db,
        data=data
    )

    if recruiter is None:
        return {
            "message": "Invalid email or password"
        }

    access_token = create_access_token(
        {
            "recruiter_id": recruiter.id,
            "company_name": recruiter.company_name,
            "role": "recruiter"
        }
    )

    return {
        "message": "Login successful",
        "recruiter_id": recruiter.id,
        "company_name": recruiter.company_name,
        "access_token": access_token,
        "token_type": "bearer"
    }



@app.put("/admin/approve-recruiter/{recruiter_id}")
def admin_approve_recruiter(
    recruiter_id: int,
    db: Session = Depends(get_db)
):

    recruiter = approve_recruiter(
        db,
        recruiter_id
    )

    if recruiter is None:
        return {
            "message": "Recruiter not found"
        }

    return {
        "message": "Recruiter approved successfully",
        "recruiter_id": recruiter.id,
        "is_verified": recruiter.is_verified
    }






@app.get(
    "/recruiter/profile",
    dependencies=[Depends(security)]
)
def recruiter_profile(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    recruiter_id = current_user["recruiter_id"]

    recruiter = get_recruiter_profile(
        db,
        recruiter_id
    )

    if recruiter is None:
        return {
            "message": "Recruiter not found"
        }

    return recruiter




@app.put(
    "/recruiter/edit-job/{job_id}",
    dependencies=[Depends(security)]
)
def recruiter_edit_job(
    job_id: int,
    data: JobUpdate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    recruiter_id = current_user["recruiter_id"]

    job = update_job(
        db=db,
        job_id=job_id,
        data=data
    )

    if job is None:
        return {
            "message": "Job not found"
        }

    return {
        "message": "Job updated successfully",
        "job_id": job.id
    }


@app.put(
    "/recruiter/job-status/{job_id}",
    dependencies=[Depends(security)]
)
def recruiter_change_job_status(
    job_id: int,
    status: str,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    recruiter_id = current_user["recruiter_id"]

    job = change_job_status(
        db=db,
        job_id=job_id,
        status=status
    )

    if job is None:
        return {
            "message": "Job not found"
        }

    return {
        "message": f"Job {status.lower()} successfully",
        "job_id": job.id,
        "status": job.status
    }






@app.delete(
    "/recruiter/delete-job/{job_id}",
    dependencies=[Depends(security)]
)
def recruiter_delete_job(
    job_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    recruiter_id = current_user["recruiter_id"]

    deleted = delete_job(
        db=db,
        job_id=job_id
    )

    if deleted is None:
        return {
            "message": "Job not found"
        }

    return {
        "message": "Job deleted successfully"
    }



@app.get(
    "/recruiter/candidate-resume/{user_id}",
    dependencies=[Depends(security)]
)
def recruiter_candidate_resume(
    user_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    resume = get_candidate_resume(
        db,
        user_id
    )

    if not resume:
        return {
            "message": "Resume not found"
        }

    return {
        "resume_id": resume.id,
        "resume_name": resume.resume_name,
        "resume_path": resume.resume_path
    }



@app.get(
    "/recruiter/search-applicants",
    dependencies=[Depends(security)]
)
def recruiter_search_applicants(
    skill: str,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    recruiter_id = current_user["recruiter_id"]

    applicants = search_applicants(
        db,
        skill
    )

    return applicants




@app.post(
    "/recruiter/schedule-interview",
    dependencies=[Depends(security)]
)
def recruiter_schedule_interview(
    data: ScheduleInterview,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    interview = schedule_interview(
        db=db,
        data=data
    )

    return {
        "message": "Interview scheduled successfully",
        "interview_id": interview.id
    }






@app.get(
    "/candidate/interviews",
    dependencies=[Depends(security)]
)
def candidate_interviews(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    interviews = get_candidate_interviews(
        db,
        user_id
    )

    return interviews






@app.get(
    "/candidate/dashboard",
    dependencies=[Depends(security)]
)
def candidate_dashboard(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    dashboard = get_candidate_dashboard(
        db,
        user_id
    )

    return dashboard




@app.get(
    "/candidate/applications",
    dependencies=[Depends(security)]
)
def candidate_applications(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    applications = get_candidate_applications(
        db,
        user_id
    )

    return applications












@app.post(
    "/recruiter/upload-hiring-document",
    dependencies=[Depends(security)]
)
async def upload_hiring_document(
    file: UploadFile = File(...),
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    recruiter_id = current_user["recruiter_id"]

    if not file.filename.endswith(".pdf"):
        return {
            "message": "Only PDF files are allowed"
        }

    os.makedirs("uploads/hiring_documents", exist_ok=True)

    file_path = f"uploads/hiring_documents/{file.filename}"

    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    extracted_data = analyze_hiring_document(
        file_path
    )

    job = create_job_from_document(
        db=db,
        recruiter_id=recruiter_id,
        extracted_data=extracted_data,
        document_path=file_path
    )

    return {
        "message": "Job created successfully from hiring document",
        "job_id": job.id,
        "job_title": job.title
    }




@app.get(
    "/candidate/profile-completion",
    dependencies=[Depends(security)]
)
def candidate_profile_completion(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    profile = db.query(Profile).filter(
        Profile.user_id == user_id
    ).first()

    skills = db.query(Skill).filter(
        Skill.user_id == user_id
    ).all()

    projects = db.query(Project).filter(
        Project.user_id == user_id
    ).all()

    certifications = db.query(Certification).filter(
        Certification.user_id == user_id
    ).all()

    resume = db.query(Resume).filter(
        Resume.user_id == user_id
    ).first()

    education = db.query(Education).filter(
        Education.user_id == user_id
    ).first()

    internships = db.query(Internship).filter(
        Internship.user_id == user_id
    ).all()

    achievements = db.query(Achievement).filter(
        Achievement.user_id == user_id
    ).all()

    score = 0

    if profile:
        score += 15

    if skills:
        score += 15

    if projects:
        score += 15

    if certifications:
        score += 10

    if resume:
        score += 15

    if education:
        score += 10

    if internships:
        score += 10

    if achievements:
        score += 10

    return {
        "profile_completion_percentage": score,
        "profile_completed": score == 100,
        "sections": {
            "profile": profile is not None,
            "skills": len(skills) > 0,
            "projects": len(projects) > 0,
            "certifications": len(certifications) > 0,
            "resume": resume is not None,
            "education": education is not None,
            "internships": len(internships) > 0,
            "achievements": len(achievements) > 0
        }
    }









@app.post("/forgot-password")
def forgot_password(
    data: ForgotPasswordRequest,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:
        return {
            "message": "User not found"
        }

    otp = str(random.randint(100000, 999999))

    user.reset_otp = otp

    db.commit()

    send_email(
    recipient_email=user.email,
    subject="AI-Hire-Go Password Reset OTP",
    body=f"Your OTP for password reset is: {otp}"
)

    return {
    "message": "OTP sent to your email"
    }


@app.post("/verify-otp")
def verify_otp(
    data: VerifyOTPRequest,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:
        return {
            "message": "User not found"
        }

    if user.reset_otp != data.otp:
        return {
            "message": "Invalid OTP"
        }

    return {
        "message": "OTP verified successfully"
    }


@app.post("/reset-password")
def reset_password(
    data: ResetPasswordRequest,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:
        return {
            "message": "User not found"
        }

    if user.reset_otp != data.otp:
        return {
            "message": "Invalid OTP"
        }

    user.password = hash_password(data.new_password)
    user.reset_otp = None

    db.commit()

    return {
        "message": "Password reset successful"
    }





@app.post(
    "/save-job",
    dependencies=[Depends(security)]
)
def save_job(
    data: SaveJobRequest,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    existing = db.query(SavedJob).filter(
        SavedJob.user_id == user_id,
        SavedJob.job_id == data.job_id
    ).first()

    if existing:
        return {
            "message": "Job already saved"
        }

    saved_job = SavedJob(
        user_id=user_id,
        job_id=data.job_id
    )

    db.add(saved_job)
    db.commit()

    return {
        "message": "Job saved successfully"
    }






@app.get(
    "/saved-jobs",
    dependencies=[Depends(security)]
)
def get_saved_jobs(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    saved_jobs = db.query(SavedJob).filter(
        SavedJob.user_id == user_id
    ).all()

    jobs = []

    for saved_job in saved_jobs:

        job = db.query(Job).filter(
            Job.id == saved_job.job_id
        ).first()

        if job:
            jobs.append(job)

    return {
        "saved_jobs": jobs
    }





@app.delete(
    "/remove-saved-job/{job_id}",
    dependencies=[Depends(security)]
)
def remove_saved_job(
    job_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user["user_id"]

    saved_job = db.query(SavedJob).filter(
        SavedJob.user_id == user_id,
        SavedJob.job_id == job_id
    ).first()

    if not saved_job:
        return {
            "message": "Saved job not found"
        }

    db.delete(saved_job)
    db.commit()

    return {
        "message": "Saved job removed successfully"
    }



from Backend.email_service import send_email


@app.get("/test-email")
def test_email():

    send_email(
        recipient_email="gahklgsdb@gmail.com",
        subject="AI-Hire-Go Test Email",
        body="Congratulations! Email notifications are working."
    )

    return {
        "message": "Email sent successfully"
    }




@app.post(
    "/logout",
    dependencies=[Depends(security)]
)
def logout():
    return {
        "message": "Logout successful. Remove the token from the client."
    }







@app.post("/admin/login")
def admin_login(
    admin: AdminLogin,
    db: Session = Depends(get_db)
):

    db_admin = db.query(Admin).filter(
        Admin.username == admin.username
    ).first()

    if not db_admin:
        return {
            "message": "Admin not found"
        }

    if not verify_password(
        admin.password,
        db_admin.password
    ):
        return {
            "message": "Invalid password"
        }

    access_token = create_access_token(
        {
            "admin_id": db_admin.id,
            "role": "admin"
        }
    )

    return {
        "message": "Admin login successful",
        "access_token": access_token,
        "token_type": "bearer"
    }





@app.get(
    "/admin/dashboard",
    dependencies=[Depends(security)]
)
def admin_dashboard(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    total_users = db.query(User).count()

    total_recruiters = db.query(Recruiter).count()

    total_jobs = db.query(Job).count()

    total_applications = db.query(JobApplication).count()

    return {
        "total_users": total_users,
        "total_recruiters": total_recruiters,
        "total_jobs": total_jobs,
        "total_applications": total_applications
    }







@app.put(
    "/admin/approve-recruiter/{recruiter_id}",
    dependencies=[Depends(security)]
)
def approve_recruiter_by_admin(
    recruiter_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    recruiter = db.query(Recruiter).filter(
        Recruiter.id == recruiter_id
    ).first()

    if not recruiter:
        return {
            "message": "Recruiter not found"
        }

    recruiter.is_verified = True

    db.commit()

    return {
        "message": "Recruiter approved successfully"
    }




@app.get(
    "/admin/recruiters",
    dependencies=[Depends(security)]
)
def get_all_recruiters(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    recruiters = db.query(Recruiter).all()

    return {
        "recruiters": recruiters
    }





@app.get(
    "/admin/users",
    dependencies=[Depends(security)]
)
def get_all_users(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    users = db.query(User).all()

    return {
        "users": users
    }




@app.get(
    "/admin/jobs",
    dependencies=[Depends(security)]
)
def get_all_jobs_admin(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    jobs = db.query(Job).all()

    return {
        "jobs": jobs
    }




@app.delete(
    "/admin/delete-job/{job_id}",
    dependencies=[Depends(security)]
)
def delete_job_by_admin(
    job_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    job = db.query(Job).filter(
        Job.id == job_id
    ).first()

    if not job:
        return {
            "message": "Job not found"
        }

    db.delete(job)
    db.commit()

    return {
        "message": "Job deleted successfully"
    }




@app.delete(
    "/admin/delete-user/{user_id}",
    dependencies=[Depends(security)]
)
def delete_user_by_admin(
    user_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        return {
            "message": "User not found"
        }

    db.delete(user)
    db.commit()

    return {
        "message": "User deleted successfully"
    }





@app.get(
    "/admin/applications",
    dependencies=[Depends(security)]
)
def get_all_applications(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    applications = db.query(JobApplication).all()

    return {
        "applications": applications
    }




@app.get(
    "/admin/analytics",
    dependencies=[Depends(security)]
)
def admin_analytics(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    return {
        "total_users": db.query(User).count(),
        "total_recruiters": db.query(Recruiter).count(),
        "total_jobs": db.query(Job).count(),
        "total_applications": db.query(JobApplication).count()
    }






@app.delete(
    "/admin/delete-recruiter/{recruiter_id}",
    dependencies=[Depends(security)]
)
def delete_recruiter_by_admin(
    recruiter_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    recruiter = db.query(Recruiter).filter(
        Recruiter.id == recruiter_id
    ).first()

    if not recruiter:
        return {
            "message": "Recruiter not found"
        }

    db.delete(recruiter)
    db.commit()

    return {
        "message": "Recruiter deleted successfully"
    }




@app.delete(
    "/admin/reject-recruiter/{recruiter_id}",
    dependencies=[Depends(security)]
)
def reject_recruiter(
    recruiter_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    recruiter = db.query(Recruiter).filter(
        Recruiter.id == recruiter_id
    ).first()

    if not recruiter:
        return {
            "message": "Recruiter not found"
        }

    db.delete(recruiter)
    db.commit()

    return {
        "message": "Recruiter rejected successfully"
    }




@app.get(
    "/admin/pending-recruiters",
    dependencies=[Depends(security)]
)
def get_pending_recruiters(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    recruiters = db.query(Recruiter).filter(
        Recruiter.is_verified == False
    ).all()

    return {
        "pending_recruiters": recruiters
    }



@app.get(
    "/admin/resumes",
    dependencies=[Depends(security)]
)
def get_all_resumes(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    resumes = db.query(Resume).all()

    return {
        "resumes": resumes
    }




@app.put(
    "/admin/deactivate-job/{job_id}",
    dependencies=[Depends(security)]
)
def deactivate_job(
    job_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    job = db.query(Job).filter(
        Job.id == job_id
    ).first()

    if not job:
        return {
            "message": "Job not found"
        }

    job.status = "Closed"

    db.commit()

    return {
        "message": "Job deactivated successfully"
    }






@app.put(
    "/admin/activate-job/{job_id}",
    dependencies=[Depends(security)]
)
def activate_job(
    job_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    job = db.query(Job).filter(
        Job.id == job_id
    ).first()

    if not job:
        return {
            "message": "Job not found"
        }

    job.status = "Open"

    db.commit()

    return {
        "message": "Job activated successfully"
    }




@app.get(
    "/admin/interview-results",
    dependencies=[Depends(security)]
)
def get_all_interview_results(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    results = db.query(InterviewResult).all()

    return {
        "interview_results": results
    }




@app.get(
    "/admin/platform-stats",
    dependencies=[Depends(security)]
)
def platform_stats(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    return {
        "users": db.query(User).count(),
        "recruiters": db.query(Recruiter).count(),
        "jobs": db.query(Job).count(),
        "applications": db.query(JobApplication).count(),
        "resumes": db.query(Resume).count(),
        "interview_results": db.query(InterviewResult).count()
    }




@app.get(
    "/admin/search-user",
    dependencies=[Depends(security)]
)
def search_user(
    email: str,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    users = db.query(User).filter(
        User.email.ilike(f"%{email}%")
    ).all()

    return {
        "users": users
    }


@app.post("/refresh-token")
def refresh_token(
    current_user=Depends(get_current_refresh_user)
):

    payload = current_user.copy()

    new_access_token = create_access_token(
        {
            "user_id": payload["user_id"],
            "email": payload["email"],
            "role": payload["role"]
        }
    )

    return {
        "access_token": new_access_token,
        "token_type": "bearer"
    }



@app.get(
    "/resume-score",
    dependencies=[Depends(security)]
)
def get_resume_score(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    user_id = current_user["user_id"]

    resume_score = (
        db.query(ResumeScore)
        .filter(ResumeScore.user_id == user_id)
        .first()
    )

    if not resume_score:
        return {
            "success": False,
            "message": "Resume score not found"
        }

    return {
        "success": True,
        "resume_score": {
            "overall_score": resume_score.overall_score,
            "grade": resume_score.grade,
            "strengths": resume_score.strengths,
            "weaknesses": resume_score.weaknesses,
            "suggestions": resume_score.suggestions,
        }
    }





@app.get(
    "/recommended-jobs",
    dependencies=[Depends(security)]
)
def get_recommended_jobs(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    user_id = current_user["user_id"]

    recommended_jobs = (
        db.query(RecommendedJob)
        .filter(RecommendedJob.user_id == user_id)
        .first()
    )

    if not recommended_jobs:
        return {
            "success": False,
            "message": "No recommended jobs found."
        }
    

    return {
        "success": True,
        "recommended_jobs": json.loads(
            recommended_jobs.recommendations
        )
    } 