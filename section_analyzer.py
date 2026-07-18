def analyze_sections(text):

    text = text.lower()

    checks = {
        "Education": ["education", "b.tech", "degree"],
        "Skills": ["skills", "technical skills"],
        "Projects": ["project", "projects"],
        "Certifications": ["certification", "certifications"],
        "Achievements": ["achievement", "achievements"],
        "Internship": ["internship"],
        "Experience": ["experience", "work experience"]
    }

    results = {}

    for section, keywords in checks.items():

        found = False

        for keyword in keywords:
            if keyword in text:
                found = True

        results[section] = found

    return results