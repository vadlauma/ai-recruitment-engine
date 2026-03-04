from backend.skill_engine import extract_skills

def match_resume(resume_text, job_description):

    # Extract skills from resume and job description
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    # Find matched skills
    matched_skills = list(set(resume_skills) & set(job_skills))

    # Find missing skills
    missing_skills = list(set(job_skills) - set(resume_skills))

    # Calculate skill match score
    skill_score = 0.0
    if len(job_skills) > 0:
        skill_score = round((len(matched_skills) / len(job_skills)) * 100, 2)

    # Return results
    return {
        "skill_score": skill_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }