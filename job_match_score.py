def calculate_match(skills, jd_text):
    if not jd_text:
        return 0.0
        
    all_skills = [
        "Python", "Java", "SQL", "Machine Learning",
        "Deep Learning", "Git", "GitHub", "Docker",
        "Azure", "AWS", "Pandas", "NumPy",
        "TensorFlow", "PyTorch",
        "Data Structures", "Algorithms"
    ]
    
    # Identify which of the known skills are required by the job description
    required_skills = []
    for skill in all_skills:
        if skill.lower() in jd_text.lower():
            required_skills.append(skill)
            
    if not required_skills:
        return 0.0
        
    # Count how many of these required skills the candidate possesses
    matched_count = 0
    for skill in required_skills:
        if skill in skills:
            matched_count += 1
            
    score = (matched_count / len(required_skills)) * 100
    return round(score, 2)
