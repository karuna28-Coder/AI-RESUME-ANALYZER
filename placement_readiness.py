def placement_readiness(
    ats_score,
    project_score,
    skills
):

    technical = min(
        len(skills) * 5,
        100
    )

    projects = project_score

    resume = ats_score

    overall = round(
        (
            technical +
            projects +
            resume
        ) / 3,
        2
    )

    return {
        "Technical": technical,
        "Projects": projects,
        "Resume": resume,
        "Overall": overall
    }