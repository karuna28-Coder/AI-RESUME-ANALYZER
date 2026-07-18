def generate_suggestions(skills, score):

    suggestions = []

    if score < 50:
        suggestions.append(
            "Add more technical skills."
        )

    if "SQL" not in skills:
        suggestions.append(
            "Learn SQL for data-related roles."
        )

    if "Docker" not in skills:
        suggestions.append(
            "Learn Docker for deployment."
        )

    if "AWS" not in skills and "Azure" not in skills:
        suggestions.append(
            "Learn a cloud platform (AWS/Azure)."
        )

    if "Data Structures" not in skills:
        suggestions.append(
            "Practice Data Structures."
        )

    if "Algorithms" not in skills:
        suggestions.append(
            "Practice Algorithms."
        )

    return suggestions