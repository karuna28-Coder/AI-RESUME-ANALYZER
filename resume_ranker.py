def rank_candidate(score, skills):

    total = score + len(skills) * 2

    if total >= 90:
        return "🏆 Excellent Candidate (Top 10%)"

    elif total >= 70:
        return "🥇 Strong Candidate (Top 25%)"

    elif total >= 50:
        return "🥈 Good Candidate (Top 50%)"

    else:
        return "🥉 Needs Improvement"