question_bank = {
    "Python": "Explain list comprehensions.",
    "SQL": "What is normalization?",
    "Machine Learning": "What is overfitting?",
    "Git": "Explain Git branching.",
    "Docker": "What is containerization?"
}

def generate_questions(skills):

    questions = []

    for skill in skills:
        if skill in question_bank:
            questions.append(question_bank[skill])

    return questions
