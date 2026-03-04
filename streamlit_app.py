import streamlit as st
from backend.matcher import match_resume

st.title("AI Recruitment Engine")

st.write("Paste a resume and job description to analyze skill matching")

# Resume input
resume_text = st.text_area("Paste Resume")

# Job description input
job_description = st.text_area("Paste Job Description")

# Button
if st.button("Analyze Resume"):

    if resume_text == "" or job_description == "":
        st.warning("Please enter both resume and job description")

    else:
        results = match_resume(resume_text, job_description)

        st.subheader("Skill Match Score")
        st.write(str(results["skill_score"]) + "%")

        st.subheader("Matched Skills")
        for skill in results["matched_skills"]:
            st.write("✔", skill)

        st.subheader("Missing Skills")
        for skill in results["missing_skills"]:
            st.write("❌", skill)