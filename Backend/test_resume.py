
from Backend.agents.skill_gap_agent import find_missing_skills

result = find_missing_skills(
    student_skills=[
        "Python",
        "SQL",
        "Pandas"
    ],
    target_role="Data Analyst"
)

print(result)