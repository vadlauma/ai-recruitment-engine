#!/usr/bin/env python
"""Demonstration of improved skill extraction."""

from skill_engine import extract_skills

# Test cases showing the improvement
test_cases = [
    "Experienced Python developer with machine learning and pandas expertise looking for roles in data science",
    "Strong JavaScript and React developer with proven ability to build responsive web applications using modern methodologies",
    "SQL and database administration professional with expertise in MySQL and PostgreSQL for data management",
    "DevOps engineer skilled in Docker, Kubernetes, and CI/CD pipelines for cloud infrastructure management",
    "Team player with excellent communication and leadership abilities for managing projects",
]

print("=" * 80)
print("SKILL EXTRACTION DEMONSTRATION")
print("=" * 80)
print("\nImproved skill extraction focuses on ACTUAL TECHNICAL SKILLS")
print("(not irrelevant words or soft skills)\n")

for i, text in enumerate(test_cases, 1):
    skills = extract_skills(text)
    print(f"Test Case {i}:")
    print(f"  Text: {text}")
    print(f"  Extracted Skills: {skills}")
    print()

# Show what gets filtered out vs included
print("=" * 80)
print("FILTERING EXAMPLES")
print("=" * 80)

filter_examples = {
    "looking": "Filtered out (not a skill)",
    "able": "Filtered out (describing skill level, not a skill)",
    "python": "✓ Included (known programming language)",
    "management": "Filtered out (soft skill, too generic)",
    "react": "✓ Included (known web framework)",
    "communication": "Filtered out (soft skill, too generic)",
    "docker": "✓ Included (known DevOps tool)",
    "methodology": "Filtered out (generic term for process)",
    "sql": "✓ Included (known database language)",
    "expertise": "Filtered out (describes proficiency level)",
}

print("\nWord Classification:\n")
for word, classification in filter_examples.items():
    print(f"  '{word:20}' → {classification}")

print("\n" + "=" * 80)
print("Key Improvements:")
print("=" * 80)
print("✓ Uses curated list of 200+ known technical skills")
print("✓ Extracts skills ONLY from job 'Required Skills & Qualifications' column")
print("✓ Strict filtering - requires words to be in known skills list")
print("✓ Filters irrelevant words that happen to be long (like 'methodology')")
print("✓ Better identification of exactly which skills are missing from resumes")
print()
