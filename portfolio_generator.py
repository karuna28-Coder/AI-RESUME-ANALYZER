import re
from gemini_feedback import generate_about_me
def extract_name(text):

    lines = text.split("\n")

    for line in lines:
        line = line.strip()

        if len(line.split()) <= 4 and len(line) > 3:

            if not any(word.lower() in line.lower() for word in [
                "resume",
                "education",
                "skills",
                "project",
                "experience",
                "summary"
            ]):

                return line

    return "Portfolio Owner"
def extract_education(text):

    education = []

    keywords = [
        "B.Tech",
        "Bachelor",
        "M.Tech",
        "Master",
        "Degree",
        "Intermediate",
        "SSC",
        "University",
        "College"
    ]

    for line in text.split("\n"):

        for keyword in keywords:

            if keyword.lower() in line.lower():

                education.append(line.strip())

                break

    return "<br>".join(education) if education else "Not Available"
def extract_certifications(text):

    certifications = []

    keywords = [
        "Certification",
        "Certified",
        "Google",
        "Microsoft",
        "AWS",
        "Azure",
        "NPTEL",
        "Coursera",
        "Udemy"
    ]

    for line in text.split("\n"):

        for keyword in keywords:

            if keyword.lower() in line.lower():

                certifications.append(line.strip())

                break

    return "<br>".join(certifications) if certifications else "Not Available"




def extract_email(text):

    emails = re.findall(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    if emails:
        return emails[0]

    return "Not Available"


def extract_phone(text):

    phones = re.findall(
        r"\+?\d[\d\s-]{8,}\d",
        text
    )

    if phones:
        return phones[0]

    return "Not Available"


def extract_projects(text):


    projects = []

    keywords = [
        "project",
        "system",
        "application",
        "prediction",
        "detection",
        "analysis",
        "portal",
        "website",
        "model"
    ]

    for line in text.split("\n"):

        for keyword in keywords:

            if keyword.lower() in line.lower():
                projects.append(line.strip())
                break

    return list(set(projects))


import os
import shutil

def generate_portfolio(text, skills):

    name = extract_name(text)
    email = extract_email(text)
    phone = extract_phone(text)
    about = generate_about_me(text)
    projects = extract_projects(text)
    education = extract_education(text)

    certifications = extract_certifications(text)

    github = extract_github(text)

    linkedin = extract_linkedin(text)

    # Read HTML template
    with open(
        "portfolio_template/index.html",
        "r",
        encoding="utf-8"
    ) as file:

        html = file.read()

    skills_html = ""

    for skill in skills:
        skills_html += f"""
<div class='skill-card'>
    {skill}
</div>
"""
    projects_html = ""

    for project in projects:
        projects_html += f"""
<div class="project-card">

<h3>{project}</h3>

<p>Project extracted from resume.</p>

</div>
"""
      
    html = html.replace("{{NAME}}", name)
    html = html.replace("{{TITLE}}", "AI & Machine Learning Engineer")
    html = html.replace("{{EMAIL}}", email)
    html = html.replace("{{PHONE}}", phone)
    html = html.replace(
        "{{ABOUT}}",
        about
    )
    html = html.replace("{{SKILLS}}", f"<ul>{skills_html}</ul>")
    html = html.replace("{{PROJECTS}}", projects_html)
    html = html.replace("{{EDUCATION}}", education)

    html = html.replace("{{CERTIFICATIONS}}", certifications)

    html = html.replace("{{LINKEDIN}}", linkedin)

    html = html.replace("{{GITHUB}}", github)

    os.makedirs("generated_portfolio", exist_ok=True)

    with open(
        "generated_portfolio/index.html",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(html)

    shutil.copy(
        "portfolio_template/style.css",
        "generated_portfolio/style.css"
    )

    shutil.copy(
        "portfolio_template/script.js",
        "generated_portfolio/script.js"
    )

    return "generated_portfolio/index.html"

def extract_linkedin(text):

    import re

    match = re.search(
        r"https?://(www\.)?linkedin\.com/[^\s]+",
        text
    )

    if match:
        return match.group()

    return "Not Available"  
def extract_github(text):

    import re

    match = re.search(
        r"https?://(www\.)?github\.com/[^\s]+",
        text
    )

    if match:
        return match.group()

    return "Not Available"    