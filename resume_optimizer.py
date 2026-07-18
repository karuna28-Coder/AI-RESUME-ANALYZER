import google.generativeai as genai

def optimize_resume(resume_text):

    prompt = f"""
You are an ATS Resume Expert.

Analyze the following resume.

Give:

1. ATS Improvement Suggestions
2. Missing Sections
3. Weak Sentences
4. Better Action Verbs
5. Overall Resume Rating out of 10

Resume:

{resume_text}
"""

    model = genai.GenerativeModel(
        "gemini-2.5-flash"
    )

    try:

        response = model.generate_content(prompt)

        return response.text

    except Exception:

        return "Unable to generate suggestions right now. Please try again later."