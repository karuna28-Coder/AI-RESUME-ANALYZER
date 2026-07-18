import pandas as pd

skills_df = pd.read_csv("skills.csv")

def extract_skills(text):

    found = []

    for skill in skills_df["Skill"]:

        if skill.lower() in text.lower():
            found.append(skill)

    return found