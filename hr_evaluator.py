import google.generativeai as genai

def evaluate_hr_answer(
    question,
    answer
):

    prompt = f"""
    HR Interview Question:
    {question}

    Candidate Answer:
    {answer}

    Evaluate the answer.

    Give:

    1. Score out of 10
    2. Strengths
    3. Improvements
    """

    model = genai.GenerativeModel(
        "gemini-2.5-flash"
    )

    try:

        response = model.generate_content(
            prompt
        )

        return response.text

    except Exception:

        return """
Gemini quota exceeded.
Try again later.
"""