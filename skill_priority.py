priority = {

    "SQL": 5,
    "Data Structures": 5,
    "Algorithms": 5,

    "Python": 4,
    "Docker": 4,
    "Git": 4,

    "AWS": 3,
    "Azure": 3,

    "TensorFlow": 3,
    "PyTorch": 3,

    "Pandas": 2,
    "NumPy": 2
}

def rank_skills(missing_skills):

    ranked = sorted(
        missing_skills,
        key=lambda x: priority.get(x, 1),
        reverse=True
    )

    return ranked