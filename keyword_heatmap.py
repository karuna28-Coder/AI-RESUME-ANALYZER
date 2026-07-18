import pandas as pd

def create_heatmap(skills):

    all_skills = [
        "Python",
        "Java",
        "SQL",
        "Machine Learning",
        "Deep Learning",
        "Git",
        "GitHub",
        "Docker",
        "AWS",
        "Azure",
        "Pandas",
        "NumPy",
        "TensorFlow",
        "PyTorch",
        "Data Structures",
        "Algorithms"
    ]

    values = []

    for skill in all_skills:

        if skill in skills:
            values.append(100)
        else:
            values.append(0)

    df = pd.DataFrame({

        "Skill": all_skills,
        "Strength": values

    })

    return df