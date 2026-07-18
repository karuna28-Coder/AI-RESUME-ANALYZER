def overall_health(
    ats_score,
    project_score,
    readiness_score
):

    return round(
        (
            ats_score +
            project_score +
            readiness_score
        ) / 3,
        2
    )