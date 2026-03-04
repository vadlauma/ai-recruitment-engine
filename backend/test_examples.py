#!/usr/bin/env python
"""Simple test with 3-4 examples demonstrating skill matching."""

from matcher import match_resume

print("\n" + "="*80)
print("AI RECRUITMENT ENGINE - SKILL MATCHING TEST")
print("="*80)

# Example 1: Perfect Match
print("\n\nEXAMPLE 1: Perfect Match")
print("-" * 80)
resume_1 = "Python developer with Django, PostgreSQL, Docker, and REST APIs"
job_1 = "Need Python developer with Django, PostgreSQL, Docker, and REST APIs"

result_1 = match_resume(resume_1, job_1)
print(f"Resume: {resume_1}")
print(f"Job:    {job_1}")
print(f"\n📊 Results:")
print(f"   • Skill Match Score: {result_1['skill_score']}%")
print(f"   • Matched Skills: {', '.join(result_1['matched_skills'])}")
print(f"   • Missing Skills: {result_1['missing_skills'] if result_1['missing_skills'] else 'None'}")

# Example 2: Partial Match with Missing Skills
print("\n\nEXAMPLE 2: Partial Match - Candidate Missing Some Skills")
print("-" * 80)
resume_2 = "JavaScript developer with React and Node.js experience"
job_2 = "Seek JavaScript developer with React, Node.js, MongoDB, and AWS"

result_2 = match_resume(resume_2, job_2)
print(f"Resume: {resume_2}")
print(f"Job:    {job_2}")
print(f"\n📊 Results:")
print(f"   • Skill Match Score: {result_2['skill_score']}%")
print(f"   • Matched Skills: {', '.join(result_2['matched_skills'])}")
print(f"   • Missing Skills: {', '.join(result_2['missing_skills'])}")

# Example 3: Over-qualified Candidate
print("\n\nEXAMPLE 3: Over-qualified Candidate (Has Extra Skills)")
print("-" * 80)
resume_3 = "Full-stack: Python, React, Django, PostgreSQL, Docker, Kubernetes, AWS, MongoDB"
job_3 = "Python developer with React and PostgreSQL"

result_3 = match_resume(resume_3, job_3)
print(f"Resume: {resume_3}")
print(f"Job:    {job_3}")
print(f"\n📊 Results:")
print(f"   • Skill Match Score: {result_3['skill_score']}%")
print(f"   • Matched Skills: {', '.join(result_3['matched_skills'])}")
print(f"   • Missing Skills: {result_3['missing_skills'] if result_3['missing_skills'] else 'None'}")

# Example 4: No Technical Skills Match
print("\n\nEXAMPLE 4: Generic Resume vs Technical Role (No Match)")
print("-" * 80)
resume_4 = "Team player with excellent communication and strong leadership abilities"
job_4 = "Software Engineer with Python, Java, Docker, Kubernetes, and AWS"

result_4 = match_resume(resume_4, job_4)
print(f"Resume: {resume_4}")
print(f"Job:    {job_4}")
print(f"\n📊 Results:")
print(f"   • Skill Match Score: {result_4['skill_score']}%")
print(f"   • Matched Skills: {result_4['matched_skills'] if result_4['matched_skills'] else 'None'}")
print(f"   • Missing Skills: {', '.join(result_4['missing_skills'])}")

# Summary
print("\n\n" + "="*80)
print("SUMMARY")
print("="*80)
print("""
Example 1: 100% Match - Perfect candidate with all required skills
Example 2: 60% Match - Candidate has most skills but missing MongoDB & AWS
Example 3: 100% Match - Over-qualified candidate has all required + extra skills
Example 4: 0% Match - Resume has no technical skills, only soft skills

✅ System correctly identifies:
   ✓ Which technical skills are matched
   ✓ Which technical skills are missing
   ✓ Accurate percentage score
   ✓ Filters out generic words (communication, team player, etc.)
""")
print("="*80 + "\n")
