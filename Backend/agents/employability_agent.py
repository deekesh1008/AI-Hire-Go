from Backend.agents.skill_gap_agent import find_missing_skills
from Backend.agents.llm import llm


def calculate_score(
    profile,
    skills,
    projects,
    certifications,
    resumes,
    education,
    internships,
    achievements
):

    score = 0

    student_skills = []
    project_names = []
    project_descriptions = []

    for project in projects:
        project_names.append(project.project_name)
        project_descriptions.append(project.project_description)

    for skill in skills:
        student_skills.append(skill.skill_name)

    # Temporary default target role
    target_role = "Python Developer"

    skill_gap = find_missing_skills(
        student_skills,
        target_role
    )

    missing_skills = skill_gap.get("missing_skills", [])

    if profile:
        score += 10

    score += min(len(skills) * 5, 30)
    score += min(len(projects) * 10, 30)
    score += min(len(certifications) * 5, 20)

    if resumes:
        score += 10

    if education:
        score += 5

    score += min(len(internships) * 10, 20)
    score += min(len(achievements) * 5, 10)

    if score > 100:
        score = 100

    if score >= 80:
        level = "Excellent"
    elif score >= 60:
        level = "Good"
    elif score >= 40:
        level = "Average"
    else:
        level = "Beginner"

    ai_response = llm.invoke(
        f"""
Analyze this student profile.

Target Role:
{target_role}

Score:
{score}

Level:
{level}

Skills:
{', '.join(student_skills)}

Projects:
{', '.join(project_names)}

Missing Skills:
{', '.join(missing_skills)}

Give:
1. One strength
2. One weakness
3. One career recommendation

Keep the response under 5 lines.
"""
    )

    return {
        "score": score,
        "level": level,
        "suggestion": ai_response.content,
        "required_skills": skill_gap.get("required_skills", []),
        "matched_skills": skill_gap.get("matched_skills", []),
        "missing_skills": missing_skills,
        "high_priority_skills": skill_gap.get("high_priority_skills", []),
        "medium_priority_skills": skill_gap.get("medium_priority_skills", []),
        "low_priority_skills": skill_gap.get("low_priority_skills", []),
        "skills_count": len(skills),
        "projects_count": len(projects),
        "certifications_count": len(certifications),
        "internships_count": len(internships),
        "achievements_count": len(achievements),
        "education_available": education is not None
    }