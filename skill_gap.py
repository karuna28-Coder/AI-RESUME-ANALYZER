role_skills = {
    "Data Scientist": [
        "Python", "SQL", "Pandas",
        "NumPy", "Machine Learning",
        "TensorFlow"
    ],

    "ML Engineer": [
        "Python", "TensorFlow",
        "PyTorch", "Docker",
        "AWS"
    ],

    "Software Engineer": [
        "Java", "Git",
        "Data Structures",
        "Algorithms"
    ]
}

def find_skill_gap(skills, role):

    required = role_skills.get(role, [])

    missing = []

    for skill in required:
        if skill not in skills:
            missing.append(skill)

    return missing