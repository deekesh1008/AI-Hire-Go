from Backend.recruiter.recruiter_models import Recruiter
from Backend.recruiter.recruiter_models import CompanyVerification
from Backend.recruiter.recruiter_models import Job
from Backend.recruiter.recruiter_models import JobApplication
from Backend.models import Resume
from Backend.models import Skill
from Backend.recruiter.recruiter_models import InterviewSchedule
from Backend.recruiter.recruiter_models import Job
from Backend.recruiter.recruiter_models import JobApplication
from datetime import datetime, timedelta



def create_recruiter(
    db,
    data,
    hashed_password
):

    recruiter = Recruiter(
        company_name=data.company_name,
        company_email=data.company_email,
        recruiter_name=data.recruiter_name,
        designation=data.designation,
        password=hashed_password
    )

    db.add(recruiter)
    db.commit()
    db.refresh(recruiter)

    return recruiter








def create_company_verification(
    db,
    data
):

    verification = CompanyVerification(
        recruiter_id=data.recruiter_id,
        employee_size=data.employee_size,
        company_address=data.company_address,
        industry=data.industry,
        gst_number=data.gst_number,
        pan_number=data.pan_number,
        website_url=data.website_url,
        linkedin_page=data.linkedin_page
    )

    db.add(verification)
    db.commit()
    db.refresh(verification)

    return verification






def create_job(
    db,
    data
):

    expiry_days = 60

    if data.job_type.lower() == "internship":
        expiry_days = 30

    job = Job(
        recruiter_id=data.recruiter_id,
        title=data.title,
        job_type=data.job_type,
        work_mode=data.work_mode,
        location=data.location,
        skills=", ".join(data.skills) if isinstance(data.skills, list) else data.skills,
        description=data.description,
        official_document=getattr(data, "official_document", None),
        creation_method=getattr(data, "creation_method", "manual"),
        created_at=datetime.utcnow(),
        expiry_date=datetime.utcnow() + timedelta(days=expiry_days)
    )

    db.add(job)
    db.commit()
    db.refresh(job)

    return job







def apply_job(
    db,
    data
):

    application = JobApplication(
        job_id=data.job_id,
        user_id=data.user_id
    )

    db.add(application)
    db.commit()
    db.refresh(application)

    return application





def update_application_status(
    db,
    data
):

    application = db.query(JobApplication).filter(
        JobApplication.id == data.application_id
    ).first()

    if not application:
        return None

    application.application_status = data.status
    application.updated_by_recruiter = data.recruiter_name

    db.commit()
    db.refresh(application)

    return application









def get_candidate_profile(
    db,
    user_id
):
    return {"user_id": user_id}





def get_dashboard_stats(db, recruiter_id):

    total_jobs = db.query(Job).filter(
        Job.recruiter_id == recruiter_id
    ).count()

    total_applications = db.query(JobApplication).join(
        Job,
        Job.id == JobApplication.job_id
    ).filter(
        Job.recruiter_id == recruiter_id
    ).count()

    shortlisted = db.query(JobApplication).join(
        Job,
        Job.id == JobApplication.job_id
    ).filter(
        Job.recruiter_id == recruiter_id,
        JobApplication.application_status == "Shortlisted"
    ).count()

    interview_scheduled = db.query(JobApplication).join(
        Job,
        Job.id == JobApplication.job_id
    ).filter(
        Job.recruiter_id == recruiter_id,
        JobApplication.application_status == "Interview Scheduled"
    ).count()

    selected = db.query(JobApplication).join(
        Job,
        Job.id == JobApplication.job_id
    ).filter(
        Job.recruiter_id == recruiter_id,
        JobApplication.application_status == "Selected"
    ).count()

    return {
        "total_jobs": total_jobs,
        "total_applications": total_applications,
        "shortlisted": shortlisted,
        "interview_scheduled": interview_scheduled,
        "selected": selected
    }




def get_job_details(db, job_id):

    job = db.query(Job).filter(
        Job.id == job_id
    ).first()

    total_applicants = db.query(JobApplication).filter(
        JobApplication.job_id == job_id
    ).count()

    shortlisted = db.query(JobApplication).filter(
        JobApplication.job_id == job_id,
        JobApplication.application_status == "Shortlisted"
    ).count()

    interview_scheduled = db.query(JobApplication).filter(
        JobApplication.job_id == job_id,
        JobApplication.application_status == "Interview Scheduled"
    ).count()

    selected = db.query(JobApplication).filter(
        JobApplication.job_id == job_id,
        JobApplication.application_status == "Selected"
    ).count()

    applicants = db.query(JobApplication).filter(
        JobApplication.job_id == job_id
    ).all()

    return {
        "job": job,
        "total_applicants": total_applicants,
        "shortlisted": shortlisted,
        "interview_scheduled": interview_scheduled,
        "selected": selected,
        "applicants": applicants
    }




def recruiter_login(
    db,
    data
):

    recruiter = db.query(Recruiter).filter(
        Recruiter.company_email == data.company_email
    ).first()

    if not recruiter:
        return None

    if recruiter.password != data.password:
        return None

    return recruiter







def approve_recruiter(
    db,
    recruiter_id
):

    recruiter = db.query(Recruiter).filter(
        Recruiter.id == recruiter_id
    ).first()

    if not recruiter:
        return None

    recruiter.is_verified = True

    db.commit()
    db.refresh(recruiter)

    return recruiter







def apply_job(
    db,
    data
):

    existing = db.query(JobApplication).filter(
        JobApplication.job_id == data.job_id,
        JobApplication.user_id == data.user_id
    ).first()

    if existing:
        return None

    application = JobApplication(
        job_id=data.job_id,
        user_id=data.user_id
    )

    db.add(application)
    db.commit()
    db.refresh(application)

    return application





def get_recruiter_profile(
    db,
    recruiter_id
):

    recruiter = db.query(Recruiter).filter(
        Recruiter.id == recruiter_id
    ).first()

    return recruiter











def update_job(
    db,
    job_id,
    data
):

    job = db.query(Job).filter(
        Job.id == job_id
    ).first()

    if not job:
        return None

    job.title = data.title
    job.description = data.description
    job.location = data.location
    job.work_mode = data.work_mode
    job.job_type = data.job_type
    job.skills = data.skills

    db.commit()
    db.refresh(job)

    return job











def change_job_status(
    db,
    job_id,
    status
):

    job = db.query(Job).filter(
        Job.id == job_id
    ).first()

    if not job:
        return None

    job.status = status

    db.commit()
    db.refresh(job)

    return job





def delete_job(
    db,
    job_id
):

    job = db.query(Job).filter(
        Job.id == job_id
    ).first()

    if not job:
        return None

    db.delete(job)
    db.commit()

    return True




def get_candidate_resume(
    db,
    user_id
):

    resume = db.query(Resume).filter(
        Resume.user_id == user_id
    ).first()

    return resume










def search_applicants(
    db,
    skill
):

    applicants = db.query(Skill).filter(
        Skill.skill_name.ilike(f"%{skill}%")
    ).all()

    return applicants





def schedule_interview(
    db,
    data
):

    interview = InterviewSchedule(
        application_id=data.application_id,
        recruiter_id=data.recruiter_id,
        interview_date=data.interview_date,
        interview_time=data.interview_time,
        interview_mode=data.interview_mode,
        meeting_link=data.meeting_link
    )

    db.add(interview)

    application = db.query(JobApplication).filter(
        JobApplication.id == data.application_id
    ).first()

    if application:
        application.application_status = "Interview Scheduled"

    db.commit()
    db.refresh(interview)

    return interview




def get_candidate_interviews(
    db,
    user_id
):

    interviews = db.query(
        InterviewSchedule
    ).join(
        JobApplication,
        InterviewSchedule.application_id == JobApplication.id
    ).filter(
        JobApplication.user_id == user_id
    ).all()

    return interviews







def get_candidate_dashboard(
    db,
    user_id
):

    total_applications = db.query(JobApplication).filter(
        JobApplication.user_id == user_id
    ).count()

    shortlisted = db.query(JobApplication).filter(
        JobApplication.user_id == user_id,
        JobApplication.application_status == "Shortlisted"
    ).count()

    interview_scheduled = db.query(JobApplication).filter(
        JobApplication.user_id == user_id,
        JobApplication.application_status == "Interview Scheduled"
    ).count()

    selected = db.query(JobApplication).filter(
        JobApplication.user_id == user_id,
        JobApplication.application_status == "Selected"
    ).count()


    applications = db.query(JobApplication).filter(
    JobApplication.user_id == user_id
    ).all()
    

    return {
    "total_applications": total_applications,
    "shortlisted": shortlisted,
    "interview_scheduled": interview_scheduled,
    "selected": selected,
    "applications": applications
}









def get_candidate_applications(
    db,
    user_id
):

    applications = db.query(
        JobApplication,
        Job
    ).join(
        Job,
        Job.id == JobApplication.job_id
    ).filter(
        JobApplication.user_id == user_id
    ).all()

    result = []

    for application, job in applications:

        result.append({
            "application_id": application.id,
            "application_status": application.application_status,
            "job_id": job.id,
            "job_title": job.title,
            "job_location": job.location,
            "job_type": job.job_type,
            "work_mode": job.work_mode
        })

    return result