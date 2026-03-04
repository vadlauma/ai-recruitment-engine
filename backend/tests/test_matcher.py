from matcher import match_resume


def test_matcher_returns_scores():
    resume = "python developer with flask and sql experience"
    job = "looking for a python developer skilled in flask and sql"
    result = match_resume(resume, job)
    # expect perfect skill match
    assert result["skill_score"] == 100.0
    assert "matched_skills" in result and "sql" in result["matched_skills"]
    assert "missing_skills" in result and len(result["missing_skills"]) == 0


def test_matcher_missing_skills_affect_score():
    resume = "python developer with flask"
    job = "python developer with flask and sql and docker"
    result = match_resume(resume, job)
    # job skills are flask, sql, docker, python -> 2/4 matched = 50%
    assert result["skill_score"] == 50.0
    assert "sql" in result["missing_skills"]
