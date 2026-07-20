from Backend.agents.llm import llm


def recommend_roles(skills, projects, education):

    skill_names = [skill.skill_name for skill in skills]

    project_names = [project.project_name for project in projects]

    degree = ""
    branch = ""

    if education:
        degree = education.degree
        branch = education.branch

    response = llm.invoke(
        f"""
        Based on the following student profile:

        Skills:
        {', '.join(skill_names)}

        Projects:
        {', '.join(project_names)}

        Degree:
        {degree}

        Branch:
        {branch}

        Recommend exactly 5 suitable job roles.

        Return ONLY a Python list.

        Example:

        [
            "Data Analyst",
            "Machine Learning Engineer",
            "Python Developer",
            "AI Engineer",
            "Business Analyst"
        ]
        """
    )

    return response.content 



from Backend.agents.llm import llm


def recommend_jobs(
    skills,
    projects,
    certifications,
    education,
    experiences,
    internships,
    achievements,
):
    skill_names = []

    for category in skills.values():
        if isinstance(category, list):
            skill_names.extend(category)

    project_names = [
        project.get("name", "")
        for project in projects
    ]

    certification_names = [
        cert.get("name", "")
        for cert in certifications
    ]

    experience_roles = [
        exp.get("role", "")
        for exp in experiences
    ]

    internship_roles = [
        internship.get("role", "")
        for internship in internships
    ]

    response = llm.invoke(
        f"""
You are an expert technical recruiter.

Candidate Profile

Skills:
{', '.join(skill_names)}

Projects:
{', '.join(project_names)}

Certifications:
{', '.join(certification_names)}

Education:
{education}

Experience:
{', '.join(experience_roles)}

Internships:
{', '.join(internship_roles)}

Achievements:
{', '.join(achievements)}

Recommend the 5 best job roles.

For each role provide:
- role
- readiness (0-100)
- suggestion

Suggestion must explain what ONE OR TWO important things are missing before the candidate is ready.

Do NOT list all missing skills.
Do NOT explain your reasoning.

Return ONLY valid JSON.

Format:

{{
  "recommended_jobs": [
    {{
      "role": "",
      "readiness": 0,
      "suggestion": ""
    }}
  ]
}}
"""
    )

    return response.content






import json
from Backend.models import RecommendedJob


def save_recommended_jobs(
    db,
    user_id,
    recommendations,
):
    db.query(RecommendedJob).filter(
        RecommendedJob.user_id == user_id
    ).delete()

    db.commit()

    new_record = RecommendedJob(
        user_id=user_id,
        recommendations=json.dumps(recommendations)
    )

    db.add(new_record)
    db.commit()