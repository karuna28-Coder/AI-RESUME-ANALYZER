def calculate_readiness(
    ats_score,
    project_score,
    skills
):

    score = 0

    # ATS Score Weight
    score += ats_score * 0.4

    # Project Score Weight
    score += project_score * 0.3

    # Skills Weight
    score += min(len(skills) * 2, 30)

    return round(score, 2)