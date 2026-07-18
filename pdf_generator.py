from fpdf import FPDF

def create_pdf(score, skills, missing_skills):

    pdf = FPDF()

    pdf.add_page()

    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, text="AI Resume Analysis Report", ln=True)

    pdf.ln(10)

    pdf.cell(200, 10, text=f"ATS Score: {score}/100", ln=True)

    pdf.ln(5)

    pdf.cell(200, 10, text="Detected Skills:", ln=True)

    for skill in skills:
        pdf.cell(200, 10, text=f"- {skill}", ln=True)

    pdf.ln(5)

    pdf.cell(200, 10, text="Missing Skills:", ln=True)

    for skill in missing_skills:
        pdf.cell(200, 10, text=f"- {skill}", ln=True)

    pdf.output("resume_report.pdf")

    return "resume_report.pdf"