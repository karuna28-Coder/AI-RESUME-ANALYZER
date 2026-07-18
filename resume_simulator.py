def simulate_improvement(current_score, missing_skills):

    predictions = []

    simulated_score = current_score

    for skill in missing_skills:

        simulated_score += 5

        if simulated_score > 100:
            simulated_score = 100

        predictions.append({
            "Skill": skill,
            "Predicted Score": simulated_score
        })

    return predictions