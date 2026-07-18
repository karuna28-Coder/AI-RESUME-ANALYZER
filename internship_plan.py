def create_plan(missing_skills):

    weeks = {}

    weeks["Week 1"] = missing_skills[:3]

    weeks["Week 2"] = missing_skills[3:6]

    weeks["Week 3"] = missing_skills[6:8]

    weeks["Week 4"] = missing_skills[8:]

    return weeks