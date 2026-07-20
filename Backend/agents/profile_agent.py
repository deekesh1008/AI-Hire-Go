from Backend.models import (
    User,
    ContactInfo,
    Profile,
    Skill,
    Project,
    Experience,
    Internship,
    Certification,
    Achievement
)


def save_user(db, user_id, data):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if user:
        user.full_name = data.full_name
        user.email = data.email


def save_contact_info(db, user_id, data):

    contact = db.query(ContactInfo).filter(
        ContactInfo.user_id == user_id
    ).first()

    if contact:

        contact.full_name = data.full_name
        contact.email = data.email
        contact.phone = data.phone
        contact.linkedin = data.linkedin
        contact.github = data.github
        contact.portfolio = data.portfolio

    else:

        contact = ContactInfo(
            user_id=user_id,
            full_name=data.full_name,
            email=data.email,
            phone=data.phone,
            linkedin=data.linkedin,
            github=data.github,
            portfolio=data.portfolio
        )

        db.add(contact)


def save_profile(db, user_id, data):

    profile = db.query(Profile).filter(
        Profile.user_id == user_id
    ).first()

    if profile:

        profile.college = data.college
        profile.branch = data.branch
        profile.graduation_year = data.graduation_year
        profile.cgpa = data.cgpa

    else:

        profile = Profile(
            user_id=user_id,
            college=data.college,
            branch=data.branch,
            graduation_year=data.graduation_year,
            cgpa=data.cgpa
        )

        db.add(profile)


def save_skills(db, user_id, skills):

    db.query(Skill).filter(
        Skill.user_id == user_id
    ).delete()

    for skill in skills:

        db.add(
            Skill(
                user_id=user_id,
                skill_name=skill["skill_name"],
                skill_level=skill["skill_level"]
            )
        )


def save_projects(db, user_id, projects):

    db.query(Project).filter(
        Project.user_id == user_id
    ).delete()

    for project in projects:

        db.add(
            Project(
                user_id=user_id,
                project_name=project["project_name"],
                project_description=project["project_description"],
                project_level=project["project_level"],
                project_link=project["project_link"]
            )
        )


def save_experiences(db, user_id, experiences):

    db.query(Experience).filter(
        Experience.user_id == user_id
    ).delete()

    for exp in experiences:

        db.add(
            Experience(
                user_id=user_id,
                company=exp["company"],
                role=exp["role"],
                duration=exp["duration"],
                description=exp["description"]
            )
        )


def save_internships(db, user_id, internships):

    db.query(Internship).filter(
        Internship.user_id == user_id
    ).delete()

    for internship in internships:

        db.add(
            Internship(
                user_id=user_id,
                company=internship["company"],
                role=internship["role"]
            )
        )


def save_certifications(db, user_id, certifications):

    db.query(Certification).filter(
        Certification.user_id == user_id
    ).delete()

    for cert in certifications:

        db.add(
            Certification(
                user_id=user_id,
                certification_name=cert["certification_name"],
                issuer=cert["issuer"],
                certificate_id=cert["certificate_id"],
                certificate_link=cert["certificate_link"]
            )
        )


def save_achievements(db, user_id, achievements):

    db.query(Achievement).filter(
        Achievement.user_id == user_id
    ).delete()

    for achievement in achievements:

        db.add(
            Achievement(
                user_id=user_id,
                achievement_text=achievement
            )
        )