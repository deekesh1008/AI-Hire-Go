from Backend.agents.llm import llm
import json


def find_missing_skills(
    student_skills,
    target_role
):

    response = llm.invoke(
        f"""
Target Role:
{target_role}

Candidate Skills:
{', '.join(student_skills)}

Analyze the candidate against the target role.

Return ONLY valid JSON.

Format:

{{
    "required_skills": [],
    "matched_skills": [],
    "missing_skills": [],
    "high_priority_skills": [],
    "medium_priority_skills": [],
    "low_priority_skills": []
}}

Rules:

Rules:

1. First determine the industry-standard skills required for the target role.
2. Do NOT use the candidate skills as the required skills list.
3. Required skills must be based on hiring expectations for the role.
4. Compare candidate skills against those requirements.
5. A skill can belong to ONLY ONE category:
   - matched_skills
   - missing_skills
6. Put critical hiring skills in high_priority_skills.
7. Put useful but non-critical skills in medium_priority_skills.
8. Put optional skills in low_priority_skills.
9. Do NOT include tools such as VS Code, Jupyter Notebook, Google Colab, GitHub unless they are genuinely important for the role.
10. Required skills should typically contain 8-15 role-specific skills.
11. Return ONLY valid JSON.
12. No markdown.
13. No explanations.
"""
    )

    result = response.content

    result = result.replace("```json", "")
    result = result.replace("```", "")
    result = result.strip()

    return json.loads(result)