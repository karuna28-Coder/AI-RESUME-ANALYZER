from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def create_pdf(score, skills, missing_skills):

    pdf_file = "Resume_Report.pdf"

    doc = SimpleDocTemplate(pdf_file)

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(f"ATS Score: {score}/100", styles["Title"])
    )

    content.append(
        Paragraph(
            "Detected Skills: " + ", ".join(skills),
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            "Missing Skills: " + ", ".join(missing_skills),
            styles["BodyText"]
        )
    )

    doc.build(content)

    return pdf_file