from Backend.agents.llm import llm

import json


def extract_interview_topics(job_description):

    response = llm.invoke(
        f"""
Analyze this job description:

{job_description}

Identify the TOP x MOST IMPORTANT skills.

For each skill determine:

1. Skill name
2. Importance
3. Expected knowledge level

Knowledge level must be EXACTLY one of:

- Basic
- Intermediate
- Advanced

Do NOT use:
Good
Strong
Moderate
Expert
Beginner

Only return:
Basic
Intermediate
Advanced

Return ONLY valid JSON.

Format:

{{
    "skills": [
        {{
            "name": "",
            "importance": "",
            "level": ""
        }}
    ]
}}

Rules:
- Choose only the x most important skills.
- Do not explain.
- Return JSON only.
"""
    )

    return response.content





def extract_interview_topics(job_description):

    response = llm.invoke(
        f"""
Analyze this job description:

{job_description}

Identify the most important technical skills.

For each skill determine:

1. Skill name
2. Importance
3. Expected knowledge level

Knowledge level must be EXACTLY one of:

- Basic
- Intermediate
- Advanced

Do NOT use:
Good
Strong
Moderate
Expert
Beginner

Only return:
Basic
Intermediate
Advanced

Return ONLY valid JSON.

Format:

{
    "interview_sections": [
        {
            "skill": "",
            "level": "",
            "questions": [
                "",
                "",
                ""
            ]
        }
    ]
}
Rules:

- Group questions by skill.
- Do NOT mix skills.
- Generate questions according to importance.

Question count:
- High importance -> 10 questions
- Medium importance -> 5 questions
- Low importance -> 3 questions

- Questions must follow the skill level.
- Basic -> basic questions.
- Intermediate -> intermediate questions.
- Advanced -> advanced questions.

- Return ONLY valid JSON.
- Do not add explanations.
- Do not add markdown.
"""
    )

    return response.content


def generate_interview_questions(
    job_description,
    extracted_skills
):

    response = llm.invoke(
        f"""
Generate interview questions.

Job Description:

{job_description}

Extracted Skills:

{extracted_skills}

Rules:

- 80% questions must come from the job description.
- High importance skills should receive more questions.
- Basic level skills should get basic questions.
- Intermediate level skills should get intermediate questions.
- Advanced level skills should get advanced questions.
- Questions should test practical knowledge.
- Return ONLY valid JSON.
- Do not add explanations.
- Do not add markdown.
- Do not add text before JSON.
- Do not add text after JSON.

Format:

{{
    "questions": [
        {{
            "skill": "",
            "question": ""
        }}
    ]
}}
"""
    )

    return response.content






def evaluate_answer(
    question,
    answer,
    skill,
    level
):

    response = llm.invoke(
        f"""
Question:
{question}

Candidate Answer:
{answer}

Skill:
{skill}

Expected Level:
{level}

Evaluate the answer.

Score from 0 to 10 based on:

1. Technical correctness
2. Completeness
3. Clarity

Return ONLY valid JSON.

Format:

{{
    "score": 0,
    "strengths": [],
    "weaknesses": [],
    "ideal_answer_summary": "",
    "recommendation": ""
}}

Rules:

- Return ONLY JSON.
- Do not add markdown.
- Do not add explanations.
- Score must be between 0 and 10.
"""
    )

    return response.content




def generate_interview_result(evaluations):

    total_score = 0

    for item in evaluations:
        total_score += item["score"]

    average_score = round(
        total_score / len(evaluations),
        2
    )

    if average_score >= 8:
        verdict = "Excellent"

    elif average_score >= 6:
        verdict = "Good"

    elif average_score >= 4:
        verdict = "Average"

    else:
        verdict = "Needs Improvement"

    response = llm.invoke(
        f"""
Interview Evaluation Results:

{evaluations}

Average Score:
{average_score}

Provide:

1. Overall Performance
2. Strongest Areas
3. Weakest Areas
4. Hiring Recommendation
5. Improvement Plan

Return ONLY valid JSON.

Format:

{{
    "overall_performance": "",
    "strongest_areas": [],
    "weakest_areas": [],
    "hiring_recommendation": "",
    "improvement_plan": []
}}

Rules:
- Return JSON only.
- No markdown.
- No explanations.
"""
    )

    feedback = response.content

    feedback = feedback.replace("```json", "")
    feedback = feedback.replace("```", "")
    feedback = feedback.strip()

    feedback = json.loads(feedback)

    return {
    "average_score": average_score,
    "verdict": verdict,
    "overall_performance": feedback["overall_performance"],
    "questions_attempted": len(evaluations),
    "feedback": feedback,
    "weakest_areas": feedback["weakest_areas"],
    "strongest_areas": feedback["strongest_areas"],
}