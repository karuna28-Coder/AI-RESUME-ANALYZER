roles = {
    "Data Scientist": ["Python", "SQL", "Machine Learning", "Pandas"],
    "ML Engineer": ["Python", "TensorFlow", "PyTorch", "Docker"],
    "Data Analyst": ["SQL", "Python", "Pandas"],
    "Software Engineer": ["Java", "Git", "Data Structures", "Algorithms"]
}

def suggest_roles(skills):

    matched_roles = []

    for role, req_skills in roles.items():

        match_count = 0

        for skill in req_skills:
            if skill in skills:
                match_count += 1

        match_percent = (match_count / len(req_skills)) * 100

        if match_percent >= 50:
            matched_roles.append(
                f"{role} ({round(match_percent)}% Match)"
            )

    return matched_roles