from Backend.agents.llm import llm


def match_job(
    skills,
    projects,
    certifications,
    education,
    internships,
    achievements,
    job_description
):

    skill_names = [skill.skill_name for skill in skills]

    project_names = [project.project_name for project in projects]

    certification_names = [
        cert.certification_name
        for cert in certifications
    ]

    internship_info = []

    for internship in internships:
        internship_info.append(
            f"{internship.role} at {internship.company}"
        )

    achievement_info = []

    for achievement in achievements:
        achievement_info.append(
            achievement.achievement_text
        )

    degree = ""
    branch = ""

    if education:
        degree = education.degree
        branch = education.branch

    response = llm.invoke(
        f"""
Candidate Profile

Skills:
{', '.join(skill_names)}

Projects:
{', '.join(project_names)}

Certifications:
{', '.join(certification_names)}

Degree:
{degree}

Branch:
{branch}

Internships:
{', '.join(internship_info)}

Achievements:
{', '.join(achievement_info)}

Job Description:

{job_description}

Compare the candidate profile with the job description.

IMPORTANT:
Consider similar technologies as partial matches.

Examples:
- Power BI ≈ Tableau
- MySQL ≈ SQL
- TensorFlow ≈ PyTorch
- GitLab ≈ Git
- Pandas ≈ Data Analysis
- NumPy ≈ Statistics

Return ONLY valid JSON.

DO NOT explain your reasoning.
DO NOT show calculations.
DO NOT add markdown.
DO NOT add text before JSON.
DO NOT add text after JSON.

Return exactly this structure:

{{
    "exact_matches": [],
    "partial_matches": [
        {{
            "required": "",
            "candidate": ""
        }}
    ],
    "missing_skills": [],
    "learning_difficulty": "",
    "estimated_learning_time": "",
    "action_plan": [],
    "reason": ""
}}

Instructions:

1. Identify exact skill matches.
2. Identify partial matches where the candidate has a related skill.
3. Identify missing skills.
4. Estimate learning difficulty:
   - Easy
   - Medium
   - Hard
5. Estimate learning time.
6. Generate 3 action plan steps.
7. Do NOT calculate a match score.
8. Do NOT decide whether the candidate should apply.
9. Leave scoring and decision making to the system.
10.If a skill appears in partial_matches, do NOT include it in missing_skills.
11.A skill can belong to ONLY ONE category:
- exact_matches
- partial_matches
- missing_skills

Never place the same skill in multiple categories.
"""
    )

    return response.content