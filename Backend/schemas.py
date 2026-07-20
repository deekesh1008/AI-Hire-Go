from pydantic import BaseModel

class UserCreate(BaseModel):
    full_name: str
    email: str
    password: str

class UserLogin(BaseModel):
    email: str
    password: str 

class ProfileCreate(BaseModel):
    full_name: str
    email: str
    phone: str
    linkedin: str
    github: str
    portfolio: str

    college: str
    branch: str
    graduation_year: int
    cgpa: float

    
class SkillCreate(BaseModel):
    skill_name: str
    skill_level: str

class ProjectCreate(BaseModel):
    project_name: str
    project_description: str
    project_level: str
    project_link: str

class CertificationCreate(BaseModel):
    certification_name: str
    issuer: str
    certificate_id: str | None = None
    certificate_link: str | None = None

class ResumeCreate(BaseModel):
    resume_name: str
    resume_path: str


class ResumeInput(BaseModel):
    resume_text: str 


class JobMatchRequest(BaseModel):
    user_id: int
    job_description: str 




class InterviewRequest(BaseModel):
    user_id: int
    job_description: str
    difficulty: str


class InterviewRequest(BaseModel):
    user_id: int
    job_description: str


class StartInterviewRequest(BaseModel):
    user_id: int
    job_description: str


class StartInterviewRequest(BaseModel):
    user_id: int
    job_description: str




class EvaluateAnswerRequest(BaseModel):
    question: str
    answer: str
    skill: str
    level: str




class InterviewResultRequest(BaseModel):
    user_id: int
    evaluations: list


class SkillGapRequest(BaseModel):
    user_id: int
    target_role: str





class ForgotPasswordRequest(BaseModel):
    email: str


class VerifyOTPRequest(BaseModel):
    email: str
    otp: str


class ResetPasswordRequest(BaseModel):
    email: str
    otp: str
    new_password: str



class AdminLogin(BaseModel):
    username: str
    password: str


    


class CompleteProfileUpdate(BaseModel):
    full_name: str
    email: str
    phone: str
    linkedin: str
    github: str
    portfolio: str

    college: str
    branch: str
    graduation_year: int
    cgpa: float

    skills: list
    projects: list
    experiences: list
    internships: list
    certifications: list
    achievements: list