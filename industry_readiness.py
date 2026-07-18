def analyze_industry_readiness(skills):

    domains = {

        "AI / ML Engineer": [
            "Python",
            "Machine Learning",
            "Deep Learning",
            "TensorFlow",
            "PyTorch"
        ],

        "Software Engineer": [
            "Java",
            "Python",
            "Git",
            "Data Structures",
            "Algorithms"
        ],

        "Data Scientist": [
            "Python",
            "SQL",
            "Pandas",
            "NumPy",
            "Machine Learning"
        ],

        "Data Analyst": [
            "SQL",
            "Pandas",
            "NumPy",
            "Excel"
        ],

        "Cloud Engineer": [
            "AWS",
            "Azure",
            "Docker",
            "Git"
        ]

    }

    result = {}

    for domain, required in domains.items():

        matched = 0

        for skill in required:

            if skill in skills:
                matched += 1

        score = round(
            matched / len(required) * 100
        )

        result[domain] = score

    return result