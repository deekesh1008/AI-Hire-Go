from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    Text,
    DateTime
)

from Backend.database import Base


class Recruiter(Base):
    __tablename__ = "recruiters"

    id = Column(Integer, primary_key=True, index=True)

    company_name = Column(String(255))
    company_email = Column(String(255), unique=True)

    recruiter_name = Column(String(255))
    designation = Column(String(255))

    password = Column(String(255))

    is_verified = Column(Boolean, default=False)


class CompanyVerification(Base):
    __tablename__ = "company_verifications"

    id = Column(Integer, primary_key=True, index=True)

    recruiter_id = Column(Integer)

    employee_size = Column(String(100))
    company_address = Column(String(500))
    industry = Column(String(255))

    gst_number = Column(String(100))
    pan_number = Column(String(100))

    website_url = Column(String(500))
    linkedin_page = Column(String(500))

    verification_status = Column(
        String(50),
        default="Pending"
    )


class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)

    recruiter_id = Column(Integer)

    title = Column(String(255))
    job_type = Column(String(100))
    work_mode = Column(String(100))

    location = Column(String(255))

    skills = Column(Text)

    description = Column(Text)

    status = Column(
        String(50),
        default="Open"
    )

    official_document = Column(String(500))

    creation_method = Column(
        String(50),
        default="manual"
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    expiry_date = Column(DateTime)


class JobApplication(Base):
    __tablename__ = "job_applications"

    id = Column(Integer, primary_key=True, index=True)

    job_id = Column(Integer)
    user_id = Column(Integer)

    application_status = Column(
        String(50),
        default="Applied"
    )

    updated_by_recruiter = Column(
        String(255),
        default=""
    )




class SavedJob(Base):
    __tablename__ = "saved_jobs"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer)

    job_id = Column(Integer)



    

class InterviewSchedule(Base):
    __tablename__ = "interview_schedules"

    id = Column(Integer, primary_key=True, index=True)

    application_id = Column(Integer)
    recruiter_id = Column(Integer)

    interview_date = Column(String(100))
    interview_time = Column(String(100))
    interview_mode = Column(String(50))

    meeting_link = Column(String(500))

    status = Column(
        String(50),
        default="Scheduled"
    )


