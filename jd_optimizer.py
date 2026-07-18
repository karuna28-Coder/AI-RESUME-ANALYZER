def optimize_resume(skills, jd_text):

    keywords = [
        "Python",
        "SQL",
        "Docker",
        "AWS",
        "Azure",
        "Git",
        "Machine Learning",
        "Deep Learning",
        "TensorFlow",
        "PyTorch",
        "Data Structures",
        "Algorithms"
    ]

    missing = []

    for keyword in keywords:

        if keyword.lower() in jd_text.lower():

            if keyword not in skills:

                missing.append(keyword)

    return missing