import streamlit as st
import pandas as pd

from resume_parser import extract_text
from skill_extractor import extract_skills
from ats_score import calculate_score
from question_generator import generate_questions
from job_matcher import suggest_roles
from roadmap import generate_roadmap
from ai_feedback import generate_feedback
from career_advisor import recommend_career
from pdf_report import create_pdf
from gemini_feedback import get_ai_feedback
from job_match_score import calculate_match
from resume_ranker import rank_candidate
from skill_gap import find_skill_gap
from improvement_suggestions import generate_suggestions
from multi_resume_ranker import rank_resumes
from section_analyzer import analyze_sections
from project_analyzer import analyze_projects
from internship_readiness import calculate_readiness
from company_ats import company_match
from jd_optimizer import optimize_resume as optimize_jd_resume
from skill_priority import rank_skills
from internship_plan import create_plan
from certification_recommender import recommend_certs
from dashboard_score import overall_health
from interview_simulator import get_questions
from placement_readiness import placement_readiness
from cover_letter_generator import generate_cover_letter
from hr_interview import get_hr_questions
from hr_evaluator import evaluate_hr_answer
from resume_completeness import check_resume
from resume_simulator import simulate_improvement
from salary_predictor import predict_salary
from industry_readiness import analyze_industry_readiness
from keyword_heatmap import create_heatmap
from resume_optimizer import optimize_resume as optimize_resume_text
from portfolio_generator import generate_portfolio

st.title("AI Resume Analyzer")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

if uploaded_file:
    with open(uploaded_file.name, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    text = extract_text(uploaded_file.name)
    completeness, completeness_score = check_resume(text)
    skills = extract_skills(text)
    heatmap = create_heatmap(skills)

    industry_scores = analyze_industry_readiness(skills)
    score = calculate_score(skills, 16)
    salary, level = predict_salary(score, skills)
    project_score, project_suggestions = analyze_projects(text)
    
    readiness_score = calculate_readiness(
        score,
        project_score,
        skills
    )
    
    sections = analyze_sections(text)
    ai_analysis = get_ai_feedback(text)
    
    selected_company = st.selectbox(
        "Select Company",
        [
            "Google",
            "Microsoft",
            "Amazon",
            "TCS",
            "Infosys"
        ]
    )
    
    selected_role = st.selectbox(
        "Choose Target Role",
        [
            "Data Scientist",
            "ML Engineer",
            "Software Engineer"
        ]
    )

    company_score, company_missing = company_match(
        skills,
        selected_company
    )

    skill_gap = find_skill_gap(
        skills,
        selected_role
    )
    
    st.subheader("Job Description Matching")
    job_description = st.text_area(
        "Paste Job Description Here"
    )
    
    if job_description:
        jd_missing = optimize_jd_resume(
            skills,
            job_description
        )

        st.subheader("ATS Optimization Report")
        if jd_missing:
            st.warning("Critical Missing Keywords")
            st.write(jd_missing)

            st.subheader("Suggested Resume Improvements")
            for skill in jd_missing:
                st.write(f"✅ Add experience related to {skill}")
        else:
            st.success("Excellent JD Match!")

    career = recommend_career(skills)
    improvements = generate_suggestions(
        skills,
        score
    )

    candidate_rank = rank_candidate(skills)
    questions = generate_questions(skills)
    matched_roles = suggest_roles(skills)

    all_skills = [
        "Python", "Java", "SQL", "Machine Learning",
        "Deep Learning", "Git", "GitHub", "Docker",
        "Azure", "AWS", "Pandas", "NumPy",
        "TensorFlow", "PyTorch",
        "Data Structures", "Algorithms"
    ]

    missing_skills = []
    for skill in all_skills:
        if skill not in skills:
            missing_skills.append(skill)
            
    ranked_skills = rank_skills(missing_skills)
    simulation = simulate_improvement(score, missing_skills)

    st.subheader("Skill Priority Ranking")
    for i, skill in enumerate(ranked_skills, start=1):
        st.write(f"{i}. {skill}")
            
    if job_description:
        match_score = calculate_match(
            skills,
            job_description
        )

        st.subheader("🎯 Resume Match Score")
        st.write(f"{match_score}%")
        st.progress(int(match_score))
         
        job_missing = []
        for skill in all_skills:
            if skill.lower() in job_description.lower():
                if skill not in skills:
                    job_missing.append(skill)

        st.subheader("Skills Required For This Job")
        st.write(job_missing)

    roadmap = generate_roadmap(missing_skills)
    feedback = generate_feedback(
        score,
        skills,
        missing_skills
    )
    
    pdf_file = create_pdf(
        score,
        skills,
        missing_skills
    )
    
    with open(pdf_file, "rb") as pdf:
        st.download_button(
            label="📄 Download PDF Report",
            data=pdf,
            file_name="Resume_Report.pdf",
            mime="application/pdf"
        )

    st.subheader("ATS Score")
    st.write(f"{score}/100")
    st.progress(int(score))
    
    st.subheader("Internship Readiness Score")
    st.write(f"{readiness_score}%")
    st.progress(min(int(readiness_score), 100))
    
    if readiness_score >= 85:
        st.success("🔥 Internship Ready")
    elif readiness_score >= 70:
        st.info("🚀 Almost Ready")
    elif readiness_score >= 50:
        st.warning("⚡ Need More Preparation")
    else:
        st.error("❌ Significant Improvement Needed")

    st.subheader("Resume Section Analysis")
    for section, present in sections.items():
        if present:
            st.success(f"✅ {section}")
        else:
            st.warning(f"⚠ Missing {section}")
            
    st.subheader("Project Quality Analysis")
    st.write(f"Project Score: {project_score}/100")
    for item in project_suggestions:
        st.write("✅", item)

    st.subheader("Detected Skills")
    st.write(skills)

    st.subheader("Resume Improvement Suggestions")
    for item in improvements:
        st.write("✅", item)

    st.subheader("Missing Skills")
    st.write(missing_skills)

    st.subheader("Learning Roadmap")
    for step in roadmap:
        st.write("✅", step)

    st.subheader("📈 Resume Improvement Simulator")
    st.write(f"Current ATS Score: {score}%")
    for item in simulation:
        st.write(
            f"➜ Learn **{item['Skill']}** → Predicted ATS Score: **{item['Predicted Score']}%**"
        )

    chart_data = pd.DataFrame({
        "Category": ["Detected", "Missing"],
        "Count": [len(skills), len(missing_skills)]
    })

    st.subheader("Skills Overview")
    st.bar_chart(chart_data.set_index("Category"))

    st.subheader("Suggestions")
    if score < 50:
        st.warning("Add more technical skills and projects.")
    elif score < 75:
        st.info("Good resume. Add certifications and advanced projects.")
    else:
        st.success("Strong resume profile.")

    st.subheader("Suitable Job Roles")
    st.write(matched_roles)
    
    st.subheader("Recommended Career Path")
    st.success(career)
    
    st.subheader("💰 AI Salary Predictor")
    st.metric(
        "Estimated Salary",
        salary
    )
    st.write(f"Profile Level: **{level}**")
    
    st.subheader("Interview Questions")
    for q in questions:
        st.write("•", q) 
        
    report = f"""
    ATS Score: {score}/100

    Detected Skills:
    {skills} 

    Missing Skills:
    {missing_skills}
     
    Suitable Job Roles:
    {matched_roles}
    """
    
    st.subheader("Candidate Ranking")
    st.write(candidate_rank)
    st.download_button(
       label="Download Resume Report",
       data=report,
       file_name="resume_report.txt",
       mime="text/plain"
    ) 
    
    st.subheader("Skill Gap Analysis")
    if skill_gap:
        st.write(skill_gap)
    else:
        st.success("You already have the required skills!")
        
    st.subheader("AI Resume Feedback")
    for item in feedback:
        st.write("💡", item)  

    st.subheader("📋 Resume Completeness Checker")
    for section, status in completeness.items():
        if status:
            st.success(f"✅ {section}")
        else:
            st.error(f"❌ {section}")

    st.write(f"Overall Completeness: {completeness_score}%")
    st.progress(completeness_score)    
        
    st.subheader("🤖 Gemini AI Analysis")
    st.write(ai_analysis)    

    st.subheader(f"{selected_company} ATS Match")
    st.write(f"{company_score}%")
    st.progress(int(company_score))

    st.subheader("Missing Company Skills")
    st.write(company_missing)

    sample_resumes = [
        {"name": "Candidate A", "score": 85},
        {"name": "Candidate B", "score": 60},
        {"name": "Candidate C", "score": 72}
    ]

    ranked = rank_resumes(sample_resumes)

    st.subheader("Multi Resume Ranking")
    for i, candidate in enumerate(ranked, start=1):
        st.write(f"{i}. {candidate['name']} - {candidate['score']}")
        
    plan = create_plan(missing_skills)

    st.subheader("30-Day Internship Plan")
    for week, skills_list in plan.items():
        st.write(f"### {week}")
        st.write(skills_list)
        
    recommended = recommend_certs(missing_skills)

    st.subheader("Recommended Certifications")
    st.write(recommended)
    
    health = overall_health(
        score,
        project_score,
        readiness_score
    )

    st.subheader("Resume Health Dashboard")
    st.write(f"Overall Health: {health}%")
    st.progress(int(health))
    
    st.subheader("Interview Simulator")
    selected_role_sim = st.selectbox(
        "Select Role for Interview Simulation",
        [
            "Data Scientist",
            "Software Engineer",
            "ML Engineer"
        ],
        key="selected_role_sim"
    )

    sim_questions = get_questions(selected_role_sim)
    for q in sim_questions:
        st.write("Q:", q)
        st.text_area(f"Answer for {q}", key=f"sim_q_{q}")
        
    placement = placement_readiness(
        score,
        project_score,
        skills
    )

    st.subheader("Placement Readiness Predictor")
    st.write(f"Technical Skills: {placement['Technical']}%")
    st.write(f"Projects: {placement['Projects']}%")
    st.write(f"Resume: {placement['Resume']}%")
    st.write(f"Overall Readiness: {placement['Overall']}%")
    st.progress(int(placement['Overall']))
    
    if "cover_letter" not in st.session_state:
        st.session_state.cover_letter = None

    if st.button("Generate Cover Letter"):
        st.session_state.cover_letter = generate_cover_letter(text)

    if st.session_state.cover_letter:
        st.subheader("Generated Cover Letter")
        st.write(st.session_state.cover_letter)
        
    st.subheader("AI Mock HR Interview Questions")
    hr_questions = get_hr_questions()
    for q in hr_questions:
        st.write(f"Q: {q}")
        st.text_area(f"Answer: {q}", key=f"hr_q_{q}")
        
    st.subheader("AI Mock HR Interview Practice")
    question = st.selectbox(
        "Choose Question",
        [
            "Tell me about yourself",
            "Why should we hire you?",
            "What are your strengths?",
            "What are your weaknesses?",
            "Where do you see yourself in 5 years?"
        ],
        key="hr_practice_question"
    )

    answer = st.text_area("Type Your Answer", key="hr_practice_answer")
    
    if "hr_scores" not in st.session_state:
        st.session_state.hr_scores = []

    if st.button("Evaluate Answer"):
        feedback = evaluate_hr_answer(
            question,
            answer
        )
        st.subheader("Interview Feedback")
        st.write(feedback)
        st.session_state.hr_scores.append(
            {
                "Question": question,
                "Feedback": feedback
            }
        )
        
    st.subheader("Interview Practice History")
    for item in st.session_state.hr_scores:
        st.write("Question:", item["Question"])
        st.write(item["Feedback"])
        st.write("------------------")
        
    st.subheader("🏢 Industry Readiness Analyzer")
    for domain, domain_score in industry_scores.items():
        col1, col2 = st.columns([3, 1])
        with col1:
            st.write(domain)
            st.progress(domain_score)
        with col2:
            st.metric("", f"{domain_score}%")
            
    st.subheader("🔥 Resume Keyword Heatmap")
    st.bar_chart(heatmap.set_index("Skill"))
    
    st.subheader("🚀 AI Resume Improvement Assistant")
    if "optimized_resume" not in st.session_state:
        st.session_state.optimized_resume = None

    if st.button("Optimize My Resume"):
        st.session_state.optimized_resume = optimize_resume_text(text)

    if st.session_state.optimized_resume:
        st.write(st.session_state.optimized_resume)
        
    st.subheader("🌐 AI Portfolio Website")
    if "portfolio_file" not in st.session_state:
        st.session_state.portfolio_file = None

    if st.button("Generate Portfolio Website"):
        st.session_state.portfolio_file = generate_portfolio(text, skills)

    if st.session_state.portfolio_file:
        st.success("Portfolio Generated Successfully!")
        with open(st.session_state.portfolio_file, "rb") as file:
            st.download_button(
                label="📥 Download Portfolio",
                data=file,
                file_name="portfolio.html",
                mime="text/html"
            )