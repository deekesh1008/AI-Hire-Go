from Backend.database import Base
from sqlalchemy import Column, Integer, String, Text

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100))
    email = Column(String(100), unique=True)
    password = Column(String(255))
    reset_otp = Column(String(10), nullable=True)


class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    college = Column(String(150))
    branch = Column(String(100))
    graduation_year = Column(Integer)
    cgpa = Column(Integer)

class Skill(Base):
    __tablename__ = "skills"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    skill_name = Column(String(100))
    skill_level = Column(String(50))


class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    project_name = Column(String(200))
    project_description = Column(String(1000))
    project_level = Column(String(50))
    project_link = Column(String(500))


class Certification(Base):
    __tablename__ = "certifications"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    certification_name = Column(String(200))
    issuer = Column(String(200))
    certificate_id = Column(String(200))
    certificate_link = Column(String(500))



class Resume(Base):
    __tablename__ = "resumes"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    resume_name = Column(String(255))
    resume_path = Column(String(500))



class ResumeScore(Base):
    __tablename__ = "resume_scores"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer)

    overall_score = Column(Integer)

    grade = Column(String(50))

    strengths = Column(String(5000))

    weaknesses = Column(String(5000))

    suggestions = Column(String(5000)) 



    

class Education(Base):
    __tablename__ = "educations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)

    degree = Column(String(200))
    branch = Column(String(200))
    college = Column(String(300))


class Internship(Base):
    __tablename__ = "internships"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)

    company = Column(String(200))
    role = Column(String(200))



class Achievement(Base):
    __tablename__ = "achievements"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)

    achievement_text = Column(String(1000))




class InterviewResult(Base):
    __tablename__ = "interview_results"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer)

    average_score = Column(Integer)

    verdict = Column(String(100))

    strongest_areas = Column(String(2000))

    overall_performance = Column(String(500))

    weakest_areas = Column(String(2000))




class ContactInfo(Base):
    __tablename__ = "contact_infos"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer)

    full_name = Column(String(200))
    email = Column(String(200))
    phone = Column(String(50))
    linkedin = Column(String(500))
    github = Column(String(500))
    portfolio = Column(String(500))



class Experience(Base):
    __tablename__ = "experiences"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer)

    company = Column(String(200))
    role = Column(String(200))
    duration = Column(String(100))
    description = Column(String(2000))






class Admin(Base):
    __tablename__ = "admins"

    id = Column(Integer, primary_key=True, index=True)

    username = Column(String(100), unique=True)

    password = Column(String(255))






class RecommendedJob(Base):
    __tablename__ = "recommended_jobs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)

    recommendations = Column(Text)