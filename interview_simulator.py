questions = {

    "Data Scientist": [

        "What is overfitting?",

        "Difference between supervised and unsupervised learning?"
    ],

    "Software Engineer": [

        "Explain OOP concepts",

        "What is a linked list?"
    ],

    "ML Engineer": [

        "What is gradient descent?",

        "Explain TensorFlow"
    ]
}

def get_questions(role):

    return questions.get(
        role,
        []
    )