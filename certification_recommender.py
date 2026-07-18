certifications = {

    "SQL":
    "HackerRank SQL",

    "Azure":
    "Azure AI Fundamentals",

    "AWS":
    "AWS Cloud Practitioner",

    "Docker":
    "Docker Essentials",

    "TensorFlow":
    "TensorFlow Developer"
}

def recommend_certs(
    missing_skills
):

    recs = []

    for skill in missing_skills:

        if skill in certifications:

            recs.append(
                certifications[skill]
            )

    return recs