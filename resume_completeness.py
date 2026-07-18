def check_resume(text):

    sections = {
        "Contact Information": ["@", "phone", "mobile", "contact"],
        "Career Objective": ["objective", "summary", "profile"],
        "Education": ["education", "b.tech", "degree", "university", "college"],
        "Skills": ["skills", "python", "java", "sql"],
        "Projects": ["project", "projects"],
        "Experience": ["experience", "internship"],
        "Certifications": ["certification", "certificate", "nptel", "microsoft"],
        "Achievements": ["achievement", "award", "winner"]
    }

    result = {}
    count = 0

    lower_text = text.lower()

    for section, keywords in sections.items():

        found = False

        for keyword in keywords:
            if keyword in lower_text:
                found = True
                break

        result[section] = found

        if found:
            count += 1

    score = round((count / len(sections)) * 100)

    return result, score