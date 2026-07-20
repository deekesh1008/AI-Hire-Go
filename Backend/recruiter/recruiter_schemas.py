from pydantic import BaseModel


class RecruiterRegister(BaseModel):
    company_name: str
    company_email: str
    recruiter_name: str
    designation: str
    password: str 





class RecruiterLogin(BaseModel):
    company_email: str
    password: str 





class CompanyVerificationCreate(BaseModel):
    recruiter_id: int

    employee_size: str
    company_address: str
    industry: str

    gst_number: str = ""
    pan_number: str = ""

    website_url: str = ""
    linkedin_page: str = ""





class JobCreate(BaseModel):
    recruiter_id: int

    title: str
    job_type: str
    work_mode: str

    location: str

    skills: list[str]

    description: str






class JobApplicationCreate(BaseModel):
    job_id: int
    user_id: int



class UpdateApplicationStatus(BaseModel):
    application_id: int
    recruiter_name: str
    status: str








class RecruiterProfileUpdate(BaseModel):
    designation: str






class JobUpdate(BaseModel):
    title: str
    description: str
    location: str
    work_mode: str
    job_type: str
    skills: str



class ScheduleInterview(BaseModel):
    application_id: int
    recruiter_id: int
    interview_date: str
    interview_time: str
    interview_mode: str
    meeting_link: str



class SaveJobRequest(BaseModel):
    job_id: int