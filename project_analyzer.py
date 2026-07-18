def analyze_projects(text):

    score = 0

    suggestions = []

    text = text.lower()

    if "github" in text:
        score += 20
    else:
        suggestions.append("Add GitHub project links")

    if "%" in text:
        score += 20
    else:
        suggestions.append("Add project accuracy/results")

    if any(word in text for word in ["python", "java", "sql", "tensorflow"]):
        score += 20
    else:
        suggestions.append("Mention technologies used")

    if any(word in text for word in ["improved", "increased", "reduced", "optimized"]):
        score += 20
    else:
        suggestions.append("Mention project impact")

    if "project" in text:
        score += 20
    else:
        suggestions.append("Add detailed project descriptions")

    return score, suggestions