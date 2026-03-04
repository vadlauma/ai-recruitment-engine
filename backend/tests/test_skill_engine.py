from skill_engine import extract_skills


def test_extract_skills_basic():
    text = "Experienced Python developer with machine learning and pandas experience"
    skills = extract_skills(text)
    assert 'python' in skills
    assert 'machine' in skills or 'machine learning' in ' '.join(skills)
    assert 'pandas' in skills


def test_extract_skills_filters_common_words():
    # words like "looking", "knowledge", "preferred" should be dropped
    text = "looking for someone with knowledge of flask and preferred experience in sql"
    skills = extract_skills(text)
    assert 'flask' in skills
    assert 'sql' in skills
    # non-skill tokens should not appear
    for bad in ('looking', 'someone', 'knowledge', 'preferred', 'experience', 'developer', 'skilled'):
        assert bad not in skills


def test_extract_skills_strips_punctuation():
    text = "flask, sql. knowledge; preferred!"
    skills = extract_skills(text)
    assert skills == ['flask', 'sql']  # only real skills remain
