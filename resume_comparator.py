import google.generativeai as genai
import os
import json
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def compare_resumes_logic(text_a, skills_a, text_b, skills_b):
    """Compares two resume versions programmatically and using Gemini AI."""
    # Programmatic skill difference
    set_a = set(skills_a)
    set_b = set(skills_b)
    
    added_skills = list(set_b - set_a)
    removed_skills = list(set_a - set_b)
    retained_skills = list(set_a & set_b)
    
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return {
            "ats_impact": "Unknown",
            "estimated_score_diff": 0,
            "key_improvements": ["Gemini API key is missing. Programmatic diff only."],
            "removed_elements_critique": ["Gemini API key is missing. Programmatic diff only."],
            "next_steps": ["Please configure GEMINI_API_KEY in the .env file to enable detailed analysis."],
            "added_skills": added_skills,
            "removed_skills": removed_skills,
            "retained_skills": retained_skills
        }
        
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("models/gemini-2.5-flash")
    
    prompt = f"""
    You are an expert technical resume reviewer.
    Compare two versions of a candidate's resume side-by-side and evaluate the updates.
    
    Resume Version A (Original):
    {text_a}
    
    Resume Version B (Updated):
    {text_b}
    
    Programmatic Skill differences detected:
    - Added Skills: {', '.join(added_skills) if added_skills else 'None'}
    - Removed Skills: {', '.join(removed_skills) if removed_skills else 'None'}
    
    Analyze:
    1. Key improvements in projects descriptions, roles, accomplishments (e.g. metrics quantified, action verbs, scope expansion).
    2. Critique of removed elements (did they remove valuable technical skills, projects, or certifications that should have stayed?).
    3. ATS impact assessment (e.g. "Significant Improvement", "Moderate Improvement", "Neutral", "Degraded").
    4. Estimated score change (integer representing score difference, e.g. +15, -5, +5).
    5. Actionable next steps for further polishing.
    
    Format the output as a valid JSON object (enclosed in ```json and ```) with these keys:
    - ats_impact: string (e.g., "Significant Improvement")
    - estimated_score_diff: integer (e.g., 10)
    - key_improvements: list of strings
    - removed_elements_critique: list of strings
    - next_steps: list of strings
    
    Return only this JSON object without any additional conversational text.
    """
    
    try:
        response = model.generate_content(prompt)
        text = response.text.strip()
        
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0].strip()
        elif "```" in text:
            text = text.split("```")[1].split("```")[0].strip()
            
        result = json.loads(text)
        result["added_skills"] = added_skills
        result["removed_skills"] = removed_skills
        result["retained_skills"] = retained_skills
        return result
    except Exception as e:
        return {
            "ats_impact": "Error during analysis",
            "estimated_score_diff": 0,
            "key_improvements": [f"Error calling Gemini: {str(e)}"],
            "removed_elements_critique": [],
            "next_steps": ["Review API configuration and try again."],
            "added_skills": added_skills,
            "removed_skills": removed_skills,
            "retained_skills": retained_skills
        }

def generate_comparison_pdf_report(name_a, score_a, name_b, score_b, analysis):
    """Generates a PDF comparison report using ReportLab and returns the filename."""
    os.makedirs("reports", exist_ok=True)
    pdf_file = "reports/Resume_Comparison_Report.pdf"
    
    doc = SimpleDocTemplate(pdf_file)
    styles = getSampleStyleSheet()
    
    # Custom heading and body styles
    title_style = ParagraphStyle(
        'RepTitle',
        parent=styles['Heading1'],
        fontSize=20,
        leading=24,
        textColor=colors.HexColor("#1A365D"),
        spaceAfter=15
    )
    
    h2_style = ParagraphStyle(
        'RepH2',
        parent=styles['Heading2'],
        fontSize=14,
        leading=18,
        textColor=colors.HexColor("#2B6CB0"),
        spaceBefore=12,
        spaceAfter=8
    )
    
    body_style = ParagraphStyle(
        'RepBody',
        parent=styles['Normal'],
        fontSize=10,
        leading=14,
        textColor=colors.HexColor("#2D3748"),
        spaceAfter=6
    )
    
    content = []
    
    # Header
    content.append(Paragraph("Resume Version Comparison Report", title_style))
    content.append(Paragraph("This report highlights structural and content differences between two uploaded resume versions.", body_style))
    content.append(Spacer(1, 10))
    
    # Score Summary Table
    table_data = [
        ["Metric", f"Version A ({name_a})", f"Version B ({name_b})", "Difference"],
        ["ATS Score", f"{score_a}/100", f"{score_b}/100", f"{score_b - score_a:+#}"],
        ["ATS Compatibility Impact", "-", analysis.get("ats_impact", "N/A"), f"{analysis.get('estimated_score_diff', 0):+#}"]
    ]
    t = Table(table_data, colWidths=[200, 130, 130, 80])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#2B6CB0")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,0), 6),
        ('TOPPADDING', (0,0), (-1,0), 6),
        ('GRID', (0,0), (-1,-1), 0.5, colors.grey),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,0), 10),
        ('BACKGROUND', (0,1), (-1,-1), colors.HexColor("#F7FAFC")),
    ]))
    content.append(t)
    content.append(Spacer(1, 15))
    
    # Skill Changes
    content.append(Paragraph("Skill Set Differences", h2_style))
    
    added_s = analysis.get("added_skills", [])
    removed_s = analysis.get("removed_skills", [])
    
    added_text = ", ".join(added_s) if added_s else "None"
    removed_text = ", ".join(removed_s) if removed_s else "None"
    
    content.append(Paragraph(f"<b>➕ Added Skills:</b> {added_text}", body_style))
    content.append(Paragraph(f"<b>➖ Removed Skills:</b> {removed_text}", body_style))
    content.append(Spacer(1, 10))
    
    # Improvements
    content.append(Paragraph("Key Improvements Detected", h2_style))
    for imp in analysis.get("key_improvements", []):
        content.append(Paragraph(f"• {imp}", body_style))
    content.append(Spacer(1, 10))
    
    # Removed elements critique
    critique = analysis.get("removed_elements_critique", [])
    if critique:
        content.append(Paragraph("Critique on Removed Content", h2_style))
        for crit in critique:
            content.append(Paragraph(f"• {crit}", body_style))
        content.append(Spacer(1, 10))
        
    # Recommendations / Next Steps
    content.append(Paragraph("Recommended Next Steps", h2_style))
    for step in analysis.get("next_steps", []):
        content.append(Paragraph(f"• {step}", body_style))
        
    doc.build(content)
    return pdf_file
