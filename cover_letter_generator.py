import google.generativeai as genai

def generate_cover_letter(
    resume_text
):

    prompt = f"""
    Generate a professional internship
    cover letter using this resume:

    {resume_text}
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
Unable to generate cover letter.
Try again later.
"""