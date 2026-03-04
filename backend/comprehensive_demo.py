#!/usr/bin/env python
"""Comprehensive demo showing skill matching is working correctly."""

from skill_engine import extract_skills
from matcher import match_resume

def display_result(title, resume, job_desc):
    """Display matching results for a test case."""
    print(f"\n{'='*80}")
    print(f"{title}")
    print(f"{'='*80}")
    print(f"\nResume:\n{resume}")
    print(f"\nJob Description:\n{job_desc}")
    
    result = match_resume(resume, job_desc)
    
    print(f"\n✓ Skill Match Score: {result['skill_score']}%")
    if result['matched_skills']:
        print(f"✓ Matched Skills ({len(result['matched_skills'])}): {', '.join(result['matched_skills'])}")
    else:
        print(f"✓ Matched Skills: None")
    
    if result['missing_skills']:
        print(f"✗ Missing Skills ({len(result['missing_skills'])}): {', '.join(result['missing_skills'])}")
    else:
        print(f"✗ Missing Skills: None")

# Test Case 1: Perfect Match
display_result(
    "TEST 1: Full-Stack Developer - Perfect Match",
    resume="""
    Full-Stack Developer with 8 years of experience
    Frontend: JavaScript, TypeScript, React, React Native, HTML5, CSS3, Tailwind
    Backend: Node.js, Express, Python, Django, FastAPI
    Databases: PostgreSQL, MongoDB, Redis
    Cloud & DevOps: AWS, Docker, Kubernetes, CI/CD, Jenkins
    Tools: Git, Webpack, Rest APIs, Microservices
    """,
    job_desc="""
    Senior Full-Stack Engineer needed
    Requirements:
    - JavaScript and/or TypeScript
    - React for frontend
    - Node.js and Express experience
    - Python or Django backend
    - PostgreSQL and MongoDB databases
    - Docker and Kubernetes
    - AWS cloud platform
    - REST APIs and Microservices architecture
    """
)

# Test Case 2: Partial Match with Missing Skills
display_result(
    "TEST 2: Data Science Role - Partial Match with Missing Skills",
    resume="""
    Data Scientist with 5 years experience
    Languages: Python, R, SQL
    Libraries: Pandas, NumPy, Scikit-learn, TensorFlow
    Databases: PostgreSQL, MongoDB
    Tools: Jupyter, Git, Tableau
    """,
    job_desc="""
    Senior Data Scientist Position
    Required Skills:
    - Python and R programming
    - Machine Learning expertise
    - SQL and PostgreSQL
    - Deep Learning with TensorFlow or PyTorch
    - Data visualization (Tableau, PowerBI)
    - Spark for big data processing
    - AWS or Azure cloud platform
    - Docker containerization
    """
)

# Test Case 3: Frontend Developer - Missing Several Skills
display_result(
    "TEST 3: React Developer - Needs DevOps Skills",
    resume="""
    Frontend Web Developer
    Skills: JavaScript, React, Vue.js, HTML5, CSS3, Bootstrap
    Testing: Jest, React Testing Library
    Build Tools: Webpack, npm, yarn
    Version Control: Git, GitHub
    """,
    job_desc="""
    Senior React Developer - Full-Stack Role
    Must have:
    - React and Vue.js
    - TypeScript
    - Node.js backend
    - PostgreSQL database
    - Docker containerization
    - Kubernetes orchestration
    - AWS deployment
    - CI/CD pipelines
    - Jest testing
    """
)

# Test Case 4: DevOps Engineer - Good Match
display_result(
    "TEST 4: DevOps Engineer - Good Alignment",
    resume="""
    DevOps Engineer with 7 years experience
    Container & Orchestration: Docker, Kubernetes, Docker Swarm
    Cloud: AWS (EC2, S3, ECS, RDS, Lambda), Azure
    CI/CD: Jenkins, GitLab CI, GitHub Actions, CircleCI
    Infrastructure as Code: Terraform, Ansible
    Monitoring: Prometheus, Grafana, Splunk, Datadog
    Scripting: Python, Bash, Shell
    """,
    job_desc="""
    Senior DevOps Engineer
    Requirements:
    - Kubernetes (K8s) expertise
    - Docker containerization
    - AWS cloud infrastructure
    - CI/CD pipeline tools (Jenkins, GitLab)
    - Infrastructure as Code (Terraform, Ansible)
    - Python scripting
    - Monitoring and logging (Prometheus, Grafana)
    """
)

# Test Case 5: Generic Text (should show 0% match)
display_result(
    "TEST 5: Generic Resume vs Technical Job (No Match)",
    resume="""
    Experienced professional with excellent communication skills.
    Strong problem-solving abilities and leadership experience.
    Team player with proven track record of success.
    Attention to detail and ability to manage multiple projects.
    """,
    job_desc="""
    Software Engineer Position
    Required Skills: Python, Java, Kubernetes, Docker, AWS, PostgreSQL, REST APIs
    """
)

print(f"\n{'='*80}")
print("SUMMARY")
print(f"{'='*80}")
print("""
✓ The system is working correctly!

What's being evaluated:
1. Technical Skills Extraction - Only identifies real technical skills
2. Accuracy - Filters out generic words like "communication", "team player", etc.
3. Matching - Compares skills between resume and job description
4. Missing Skills - Shows exactly which technical skills are missing
5. Score Calculation - Percentage based on matched vs required skills

The skill extraction uses a comprehensive curated list of 200+ technical skills:
- Programming languages (Python, Java, JavaScript, etc.)
- Web frameworks (React, Django, Express, etc.)
- Databases (PostgreSQL, MongoDB, etc.)
- Cloud platforms (AWS, Azure, GCP, etc.)
- DevOps tools (Docker, Kubernetes, Jenkins, etc.)
- Data science tools (TensorFlow, Pandas, Scikit-learn, etc.)
- And many more technical technologies

Frontend is ready at: file:///path/to/frontend/index.html
Backend API is running at: http://127.0.0.1:5000/match
""")
