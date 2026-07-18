def rank_resumes(resume_data):

    ranked = sorted(
        resume_data,
        key=lambda x: x["score"],
        reverse=True
    )

    return ranked