import google.generativeai as genai
import os
import json

company_requirements = {
    "Google": [
        "Python",
        "Data Structures",
        "Algorithms",
        "SQL",
        "Machine Learning"
    ],
    "Microsoft": [
        "Python",
        "Azure",
        "SQL",
        "Git"
    ],
    "Amazon": [
        "Java",
        "Data Structures",
        "Algorithms",
        "AWS"
    ],
    "Adobe": [
        "C++",
        "Java",
        "JavaScript",
        "SQL",
        "Cloud Services"
    ],
    "Atlassian": [
        "Java",
        "JavaScript",
        "React",
        "Git",
        "Agile"
    ],
    "Oracle": [
        "Java",
        "SQL",
        "Database Design",
        "Cloud Infrastructure",
        "Linux"
    ],
    "Walmart": [
        "Java",
        "Python",
        "SQL",
        "Cloud Platforms",
        "Microservices"
    ],
    "TCS": [
        "Java",
        "SQL",
        "Git"
    ],
    "Infosys": [
        "Python",
        "SQL",
        "Git"
    ]
}

def company_match(skills, company):
    """Preserves original programmatic matching logic for backwards compatibility."""
    required = company_requirements.get(company, [])
    if not required:
        return 0, []
    matched = 0
    missing = []
    
    # Simple case-insensitive matching
    skills_lower = [s.lower() for s in skills]
    for skill in required:
        if skill.lower() in skills_lower:
            matched += 1
        else:
            missing.append(skill)
            
    score = round((matched / len(required)) * 100, 2)
    return score, missing

def company_match_advanced(skills, resume_text, company):
    """Uses Gemini AI to perform advanced company-specific resume evaluation and optimization."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        score, missing = company_match(skills, company)
        return {
            "score": score,
            "cultural_feedback": "Gemini API key is not configured in .env file. Setup the key to retrieve advanced company expectations.",
            "missing_keywords": missing,
            "bullet_rewrites": []
        }
        
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("models/gemini-2.5-flash")
    
    prompt = f"""
    You are an expert technical recruiter specializing in matching candidates to top tech firms.
    Evaluate the candidate's resume for compatibility with the company '{company}'.
    
    Candidate Resume Text:
    {resume_text}
    
    Candidate Extracted Skills:
    {', '.join(skills)}
    
    Company Core Requirements (Programmatic list):
    {', '.join(company_requirements.get(company, []))}
    
    Analyze:
    1. ATS score out of 100 based on '{company}' standards, tech stack, and engineering bar.
    2. Cultural & Role Alignment (e.g. Google's focus on scale/DSA, Amazon's Leadership Principles, Atlassian's agile culture, Adobe's cloud services).
    3. Missing company-specific keywords, frameworks, or tools.
    4. 3 suggested resume bullet-point rewrites from the candidate's projects/experience to highlight scale, impact, or ownership.
    
    Format the output as a valid JSON object with the keys:
    - score: integer (0 to 100)
    - cultural_feedback: string (paragraphs analyzing cultural fit and hiring bar)
    - missing_keywords: list of strings (company-specific skills/methodologies/keywords missing)
    - bullet_rewrites: list of objects, each containing:
       - before: "original sentence from resume"
       - after: "optimized sentence"
       - reason: "why this rewrite is better for '{company}'"
       
    Return ONLY the raw JSON block inside ```json and ```. Do not include normal conversational text.
    """
    
    try:
        response = model.generate_content(prompt)
        text = response.text.strip()
        
        # Parse JSON
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0].strip()
        elif "```" in text:
            text = text.split("```")[1].split("```")[0].strip()
            
        result = json.loads(text)
        return result
    except Exception as e:
        score, missing = company_match(skills, company)
        return {
            "score": score,
            "cultural_feedback": f"Gemini error occurred during advanced evaluation: {str(e)}",
            "missing_keywords": missing,
            "bullet_rewrites": []
        }