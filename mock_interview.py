import google.generativeai as genai
import os
import json
from hr_interview import get_hr_questions
from interview_simulator import get_questions as get_tech_questions

# Standard fallbacks for behavioral and resume-based questions
behavioral_fallbacks = [
    "Describe a time when you had to work under a tight deadline and how you handled it.",
    "Tell me about a time you had a conflict with a team member. How was it resolved?",
    "Explain a situation where you made a mistake at work/school. What did you learn?",
    "Tell me about a project you led. What challenges did you face and how did you overcome them?",
    "Describe a situation where you had to learn a new tool or technology quickly. What was your process?"
]

resume_fallbacks = [
    "Can you walk me through the most challenging project listed on your resume?",
    "Explain the architecture and technical choices behind your key project.",
    "How did you implement the core skills mentioned on your resume in a practical project?",
    "Describe an achievement on your resume that you are most proud of and why.",
    "If you had to redo one of the projects on your resume with current technologies, what would you change?"
]

def generate_mock_questions(resume_text, role, interview_type):
    """Generates 5 targeted questions based on the candidate's resume, target role, and interview type."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return get_fallback_questions(role, interview_type)
        
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("models/gemini-2.5-flash")
    
    resume_context = f"Candidate Resume:\n{resume_text}" if resume_text else "No resume uploaded."
    
    prompt = f"""
    You are an expert technical interviewer for the role '{role}'.
    Generate 5 distinct and challenging interview questions for a '{interview_type}' interview.
    
    {resume_context}
    
    Guidelines:
    - If interview type is 'HR': Generate standard human resource and cultural fit questions.
    - If interview type is 'Technical': Generate role-specific technical questions (Data Structure, algorithms, system design, coding scenarios).
    - If interview type is 'Behavioral': Generate STAR-based behavioral questions.
    - If interview type is 'Resume-Based': Focus deeply on the candidate's projects, technologies, and experience in their resume.
    
    Response format MUST be a valid JSON list of strings (enclosed in ```json and ```).
    Example:
    ```json
    [
      "Question 1?",
      "Question 2?",
      "Question 3?",
      "Question 4?",
      "Question 5?"
    ]
    ```
    Do not add any conversational words or explanation.
    """
    
    try:
        response = model.generate_content(prompt)
        text = response.text.strip()
        
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0].strip()
        elif "```" in text:
            text = text.split("```")[1].split("```")[0].strip()
            
        questions = json.loads(text)
        if isinstance(questions, list) and len(questions) > 0:
            return questions
        return get_fallback_questions(role, interview_type)
    except Exception:
        return get_fallback_questions(role, interview_type)

def get_fallback_questions(role, interview_type):
    """Provides local pre-configured questions if the AI fails."""
    if interview_type == "HR":
        return get_hr_questions()[:5]
    elif interview_type == "Technical":
        techs = get_tech_questions(role)
        if techs:
            # Pad to 5 questions if needed
            while len(techs) < 5:
                techs.append(f"Explain the lifecycle of a typical {role} project.")
            return techs[:5]
        return [
            "Explain standard Object Oriented Programming concepts.",
            "What is a hash table and how does it resolve collisions?",
            "Explain the difference between SQL and NoSQL databases.",
            "What are the key differences between REST APIs and gRPC?",
            "What is CI/CD and why is it important in production?"
        ]
    elif interview_type == "Behavioral":
        return behavioral_fallbacks[:5]
    else:  # Resume-Based
        return resume_fallbacks[:5]

def evaluate_mock_answer(question, answer, role, interview_type):
    """Evaluates the candidate's answer, returning feedback, scores, and a suggested model answer."""
    if not answer.strip():
        return {
            "feedback": "No answer was provided. Please type your answer before submitting.",
            "confidence_score": 0,
            "communication_score": 0,
            "model_answer": "Provide an answer to get feedback."
        }
        
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return {
            "feedback": "Gemini API key is not configured. Programmatic mock evaluation is disabled.",
            "confidence_score": 5,
            "communication_score": 5,
            "model_answer": "To enable Gemini evaluations, configure the GEMINI_API_KEY in your .env file."
        }
        
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("models/gemini-2.5-flash")
    
    prompt = f"""
    You are an expert interviewer evaluating a candidate for the '{role}' position.
    Review their answer to the following question.
    
    Question: {question}
    Candidate's Answer: {answer}
    Interview Type: {interview_type}
    
    Evaluate the response and provide:
    1. Overall Feedback (highlighting strengths, structure, correctness, and missing points).
    2. Confidence Score (integer from 1 to 10 assessing clarity, certainty, and content delivery).
    3. Communication Score (integer from 1 to 10 assessing grammar, professional tone, and conciseness).
    4. Suggested Model Answer (a high-quality, comprehensive reference response).
    
    Response format MUST be a valid JSON object (enclosed in ```json and ```):
    ```json
    {{
      "feedback": "Detailed evaluation...",
      "confidence_score": 8,
      "communication_score": 9,
      "model_answer": "Model answer goes here..."
    }}
    ```
    Return only this JSON object without any additional comments.
    """
    
    try:
        response = model.generate_content(prompt)
        text = response.text.strip()
        
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0].strip()
        elif "```" in text:
            text = text.split("```")[1].split("```")[0].strip()
            
        result = json.loads(text)
        return result
    except Exception as e:
        return {
            "feedback": f"An error occurred during evaluation: {str(e)}",
            "confidence_score": 5,
            "communication_score": 5,
            "model_answer": "Evaluation failed. Please check Gemini quota or logs."
        }
