from skill_engine import extract_skills


def match_resume(resume_text, job_description):

    # Extract skills from each piece of text
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    # Compute which skills overlap / are missing
    matched_skills = list(set(resume_skills) & set(job_skills))
    missing_skills = list(set(job_skills) - set(resume_skills))

    # skill-based score: percent of job skills found in resume
    skill_score = 0.0
    if job_skills:
        skill_score = round(len(matched_skills) / len(job_skills) * 100, 2)

    return {
        "skill_score": skill_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }