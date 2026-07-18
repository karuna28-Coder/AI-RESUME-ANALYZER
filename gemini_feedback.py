import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("models/gemini-2.5-flash")


def get_ai_feedback(resume_text):

    prompt = f"""
    Analyze this resume and provide:

    1. Strengths
    2. Weaknesses
    3. Missing Skills
    4. Career Advice

    Resume:

    {resume_text}
    """
    try:
       response = model.generate_content(prompt)
       return response.text

    except Exception as e:
        return """
⚠ Gemini API Limit Reached

Please wait 1 minute and refresh.

The rest of the Resume Analyzer will continue working normally.
"""
def generate_about_me(text):

    prompt = f"""
You are a professional resume writer.

Generate a professional About Me section for a portfolio website.

Rules:
- Maximum 80 words.
- Professional tone.
- Highlight strengths, skills and career goals.
- Return only the paragraph.

Resume:

{text}
"""

    response = model.generate_content(prompt)

    return response.text.strip()