import google.generativeai as genai

def ask_resume_bot(resume_text, question):

    prompt = f"""
    Resume Content:

    {resume_text}

    User Question:
    {question}

    Give a concise career-focused answer.
    """

    model = genai.GenerativeModel(
        "gemini-2.5-flash"
    )
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception:
        return "Gemini quota exceeded. Please try again later."
    