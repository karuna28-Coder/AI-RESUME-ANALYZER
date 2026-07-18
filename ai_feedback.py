def generate_feedback(score, skills, missing_skills):

    feedback = []

    if score < 50:
        feedback.append("Your resume needs significant improvement.")
    elif score < 75:
        feedback.append("Your resume is decent but can be improved.")
    else:
        feedback.append("Your resume is strong.")

    if len(missing_skills) > 0:
        feedback.append(
            "Consider learning: " +
            ", ".join(missing_skills[:5])
        )

    return feedback