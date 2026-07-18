def predict_salary(score, skills):

    skill_count = len(skills)

    if score >= 90 and skill_count >= 12:
        salary = "₹15 - ₹20 LPA"
        level = "Excellent"

    elif score >= 80 and skill_count >= 10:
        salary = "₹12 - ₹15 LPA"
        level = "Very Good"

    elif score >= 70 and skill_count >= 8:
        salary = "₹9 - ₹12 LPA"
        level = "Good"

    elif score >= 60 and skill_count >= 6:
        salary = "₹7 - ₹9 LPA"
        level = "Average"

    elif score >= 50:
        salary = "₹5 - ₹7 LPA"
        level = "Needs Improvement"

    else:
        salary = "₹3 - ₹5 LPA"
        level = "Beginner"

    return salary, level