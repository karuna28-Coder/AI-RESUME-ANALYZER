import streamlit as st
import pandas as pd
import os

# Import original analytical libraries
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
from company_ats import company_match, company_match_advanced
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

# Import new extension modules
import database as db
import github_analyzer as gh
import mock_interview as mi
import resume_comparator as rc

# Configure Page Layout & Title
st.set_page_config(
    page_title="AI Resume Analyzer & Professional Suite",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize Session States
if "resume_text" not in st.session_state:
    st.session_state.resume_text = None
if "resume_name" not in st.session_state:
    st.session_state.resume_name = None
if "mock_questions" not in st.session_state:
    st.session_state.mock_questions = []
if "mock_question_idx" not in st.session_state:
    st.session_state.mock_question_idx = 0
if "mock_answers" not in st.session_state:
    st.session_state.mock_answers = {}
if "mock_evaluations" not in st.session_state:
    st.session_state.mock_evaluations = {}
if "mock_interview_active" not in st.session_state:
    st.session_state.mock_interview_active = False

def inject_custom_css():
    """Applies modern aesthetics: typography, cards, gradients, and custom scrollbars."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap');
        
        /* Typography overrides */
        html, body, [class*="css"] {
            font-family: 'Outfit', sans-serif;
        }
        
        /* Elegant Gradient Titles */
        .gradient-title {
            background: linear-gradient(135deg, #4A5568 0%, #1A202C 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-size: 2.5rem;
            font-weight: 800;
            margin-bottom: 20px;
        }
        
        /* Premium Card Containers */
        .premium-card {
            background: rgba(255, 255, 255, 0.05);
            border-radius: 16px;
            border: 1px solid rgba(255, 255, 255, 0.1);
            padding: 24px;
            margin-bottom: 20px;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.08);
            transition: all 0.3s ease;
        }
        .premium-card:hover {
            transform: translateY(-2px);
            border-color: rgba(255, 255, 255, 0.2);
            box-shadow: 0 12px 40px 0 rgba(0, 0, 0, 0.12);
        }
        
        /* Custom badging styling */
        .success-badge {
            background-color: rgba(72, 187, 120, 0.15);
            color: #48bb78;
            padding: 6px 12px;
            border-radius: 8px;
            font-weight: 600;
            display: inline-block;
        }
        .warning-badge {
            background-color: rgba(236, 201, 75, 0.15);
            color: #ecc94b;
            padding: 6px 12px;
            border-radius: 8px;
            font-weight: 600;
            display: inline-block;
        }
        .error-badge {
            background-color: rgba(245, 101, 101, 0.15);
            color: #f56565;
            padding: 6px 12px;
            border-radius: 8px;
            font-weight: 600;
            display: inline-block;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

inject_custom_css()

# Sidebar Setup
with st.sidebar:
    st.markdown("<h2 class='gradient-title' style='font-size:1.8rem;'>💼 AI Resume Suite</h2>", unsafe_allow_html=True)
    
    # Global Resume Upload Box
    st.markdown("### Upload Target Resume")
    uploaded_file = st.file_uploader(
        "Upload PDF Resume to activate analysis features",
        type=["pdf"],
        key="global_resume_uploader",
        help="Upload your master resume. The details will populate across all tabs."
    )
    
    # Process and cache resume content globally
    if uploaded_file:
        if st.session_state.resume_name != uploaded_file.name:
            with st.spinner("Processing resume components..."):
                with open(uploaded_file.name, "wb") as f:
                    f.write(uploaded_file.getbuffer())
                
                text = extract_text(uploaded_file.name)
                skills = extract_skills(text)
                heatmap = create_heatmap(skills)
                industry_scores = analyze_industry_readiness(skills)
                score = calculate_score(skills, 16)
                salary, level = predict_salary(score, skills)
                project_score, project_suggestions = analyze_projects(text)
                readiness_score = calculate_readiness(score, project_score, skills)
                sections = analyze_sections(text)
                ai_analysis = get_ai_feedback(text)
                career = recommend_career(skills)
                improvements = generate_suggestions(skills, score)
                candidate_rank = rank_candidate(score, skills)
                questions = generate_questions(skills)
                matched_roles = suggest_roles(skills)
                
                all_skills = [
                    "Python", "Java", "SQL", "Machine Learning",
                    "Deep Learning", "Git", "GitHub", "Docker",
                    "Azure", "AWS", "Pandas", "NumPy",
                    "TensorFlow", "PyTorch",
                    "Data Structures", "Algorithms"
                ]
                missing_skills = [s for s in all_skills if s not in skills]
                ranked_skills = rank_skills(missing_skills)
                simulation = simulate_improvement(score, missing_skills)
                roadmap = generate_roadmap(missing_skills)
                feedback = generate_feedback(score, skills, missing_skills)
                plan = create_plan(missing_skills)
                recommended_certs_list = recommend_certs(missing_skills)
                health = overall_health(score, project_score, readiness_score)
                placement_res = placement_readiness(score, project_score, skills)
                completeness_dict, completeness_score = check_resume(text)
                
                # Cache everything in session_state
                st.session_state.resume_name = uploaded_file.name
                st.session_state.resume_text = text
                st.session_state.resume_skills = skills
                st.session_state.resume_heatmap = heatmap
                st.session_state.resume_industry_scores = industry_scores
                st.session_state.resume_score = score
                st.session_state.resume_salary = salary
                st.session_state.resume_level = level
                st.session_state.resume_project_score = project_score
                st.session_state.resume_project_suggestions = project_suggestions
                st.session_state.resume_readiness_score = readiness_score
                st.session_state.resume_sections = sections
                st.session_state.resume_ai_analysis = ai_analysis
                st.session_state.resume_career = career
                st.session_state.resume_improvements = improvements
                st.session_state.resume_rank = candidate_rank
                st.session_state.resume_questions = questions
                st.session_state.resume_roles = matched_roles
                st.session_state.resume_missing_skills = missing_skills
                st.session_state.resume_ranked_skills = ranked_skills
                st.session_state.resume_simulation = simulation
                st.session_state.resume_roadmap = roadmap
                st.session_state.resume_feedback = feedback
                st.session_state.resume_plan = plan
                st.session_state.resume_certs = recommended_certs_list
                st.session_state.resume_health = health
                st.session_state.resume_placement = placement_res
                st.session_state.resume_completeness = completeness_dict
                st.session_state.resume_completeness_score = completeness_score
                
                # Save initial analytics record to database
                db.save_resume_record(
                    uploaded_file.name,
                    score,
                    completeness_score,
                    project_score,
                    readiness_score,
                    health
                )
                st.success(f"Resume {uploaded_file.name} successfully parsed!")

    st.markdown("---")
    menu = st.radio(
        "Navigate Suite Pages",
        [
            "🏠 Executive Dashboard",
            "📄 Resume Analyzer & Optimizer",
            "🏢 Company-Specific ATS Optimizer",
            "💻 GitHub Profile Analyzer",
            "💬 AI Mock Interview",
            "🔄 Resume Version Comparison"
        ]
    )

# ----------------- PAGE 1: EXECUTIVE DASHBOARD -----------------
if menu == "🏠 Executive Dashboard":
    st.markdown("<h1 class='gradient-title'>🏠 Executive Analytics Dashboard</h1>", unsafe_allow_html=True)
    
    if not st.session_state.resume_text:
        st.info("💡 Please upload a Resume in the sidebar or Resume Analyzer page to unlock full analytics.")
        
    # Standard overview metrics
    cols = st.columns(4)
    with cols[0]:
        h_score = st.session_state.resume_health if st.session_state.resume_text else 0
        st.metric("Overall Resume Health", f"{h_score}%", help="Balanced index of ATS, Project, and Readiness scores.")
    with cols[1]:
        a_score = st.session_state.resume_score if st.session_state.resume_text else 0
        st.metric("ATS Match Score", f"{a_score}/100", help="Keyword alignment against core technologies.")
    with cols[2]:
        c_score = st.session_state.resume_completeness_score if st.session_state.resume_text else 0
        st.metric("Completeness Score", f"{c_score}%", help="Proportion of standard resume sections identified.")
    with cols[3]:
        r_score = st.session_state.resume_readiness_score if st.session_state.resume_text else 0
        st.metric("Industry Readiness", f"{r_score}%", help="Candidate index based on technical skills and projects.")
        
    st.markdown("---")
    
    dash_col1, dash_col2 = st.columns([3, 2])
    
    with dash_col1:
        # ATS Score Trend
        st.subheader("📈 ATS Compatibility & Score Trend")
        resumes_history = db.get_resume_records()
        if resumes_history:
            df = pd.DataFrame(resumes_history)
            df['Date'] = pd.to_datetime(df['timestamp']).dt.strftime('%b %d, %H:%M')
            chart_df = df[['Date', 'score', 'health', 'readiness']].set_index('Date')
            st.line_chart(chart_df)
        else:
            st.info("No historical resume evaluations found. Upload a resume to populate history.")
            
        # Skill Distribution Chart
        if st.session_state.resume_text:
            st.subheader("📊 Skill Set Distribution")
            chart_data = pd.DataFrame({
                "Category": ["Detected Skills", "Missing Skills"],
                "Count": [len(st.session_state.resume_skills), len(st.session_state.resume_missing_skills)]
            })
            st.bar_chart(chart_data.set_index("Category"))
            
            st.subheader("💼 Career Suitability Indicator")
            scol1, scol2 = st.columns(2)
            with scol1:
                st.metric("Estimated Salary Prediction", st.session_state.resume_salary)
                st.markdown(f"**Experience Level Profile:** `{st.session_state.resume_level}`")
            with scol2:
                st.write("**Suitable Job Roles:**")
                st.write(", ".join(st.session_state.resume_roles))
                st.markdown(f"**Recommended Career Path:** `{st.session_state.resume_career}`")
                
    with dash_col2:
        if st.session_state.resume_text:
            # Completeness Check
            st.subheader("📋 Section Verification")
            for section, status in st.session_state.resume_completeness.items():
                if status:
                    st.markdown(f"✅ **{section}**")
                else:
                    st.markdown(f"❌ **{section}** (Missing)")
                    
            st.markdown("---")
            
            # Skill Priority Recommendations
            st.subheader("⚡ Skill Priority Upgrades")
            st.write("Target these missing keywords to optimize your ATS score:")
            for i, skill in enumerate(st.session_state.resume_ranked_skills[:4], start=1):
                st.write(f"**{i}. {skill}** (Predicted Score Boost: `{st.session_state.resume_simulation[min(i-1, len(st.session_state.resume_simulation)-1)]['Predicted Score']}%`)")
                
            st.markdown("---")
            
            # 30-Day Internship Action Plan snippet
            st.subheader("📅 30-Day Preparation Plan")
            for week, skills_list in list(st.session_state.resume_plan.items())[:2]:
                st.markdown(f"**{week}:** {skills_list}")
                
            # Certifications list
            st.subheader("🎓 Recomended Certifications")
            st.write(", ".join(st.session_state.resume_certs[:4]))
        else:
            st.info("Upload a resume in the sidebar to populate score metrics, skill counts, section analysis, and personalized roadmaps.")

# ----------------- PAGE 2: RESUME ANALYZER & OPTIMIZER -----------------
elif menu == "📄 Resume Analyzer & Optimizer":
    st.markdown("<h1 class='gradient-title'>📄 Resume Analysis & Optimization Engine</h1>", unsafe_allow_html=True)
    
    if not st.session_state.resume_text:
        st.warning("⚠️ Please upload a resume PDF to run the optimization engine.")
    else:
        # Layout splitting
        an_col1, an_col2 = st.columns([1, 1])
        
        with an_col1:
            st.subheader("🔥 Resume Keyword Heatmap")
            st.bar_chart(st.session_state.resume_heatmap.set_index("Skill"))
            
            st.subheader("📂 Project Quality Check")
            st.write(f"**Project Evaluation Score:** `{st.session_state.resume_project_score}/100`")
            for item in st.session_state.resume_project_suggestions:
                st.write("💡", item)
                
            st.subheader("💡 Technical Placement readiness")
            p_res = st.session_state.resume_placement
            st.write(f"• Technical Skills Score: `{p_res['Technical']}%`")
            st.write(f"• Projects Quality Score: `{p_res['Projects']}%`")
            st.write(f"• Resume Layout Score: `{p_res['Resume']}%`")
            st.write(f"• Overall Readiness Score: `{p_res['Overall']}%`")
            st.progress(int(p_res['Overall']))
            
            st.subheader("🛣️ Personalized Learning Roadmap")
            for step in st.session_state.resume_roadmap:
                st.write("✓", step)
                
        with an_col2:
            st.subheader("🤖 Gemini AI Feedback")
            st.write(st.session_state.resume_ai_analysis)
            
            st.subheader("📝 Job Description Matching")
            jd_input = st.text_area("Paste Job Description to Check Fit", height=150)
            if jd_input:
                jd_missing_list = optimize_jd_resume(st.session_state.resume_skills, jd_input)
                match_percentage = calculate_match(st.session_state.resume_skills, jd_input)
                
                st.markdown(f"**Job Match Compatibility: `{match_percentage}%`**")
                st.progress(int(match_percentage))
                
                if jd_missing_list:
                    st.warning("Critical Missing Skills in current resume:")
                    st.write(", ".join(jd_missing_list))
                else:
                    st.success("Your resume aligns perfectly with the target JD!")
            
            st.markdown("---")
            
            # Interactive Generators
            st.subheader("🛠️ AI Generation & Optimization Tools")
            
            # Cover Letter
            if st.button("Generate Cover Letter", key="gen_cl_btn"):
                with st.spinner("Drafting cover letter..."):
                    cl_text = generate_cover_letter(st.session_state.resume_text)
                    st.text_area("Generated Cover Letter", cl_text, height=200)
                    
            # Optimize Text
            if st.button("AI Resume Text Optimizer (Instant Rewrite)", key="opt_res_btn"):
                with st.spinner("Rewriting resume bullet points..."):
                    opt_text = optimize_resume_text(st.session_state.resume_text)
                    st.text_area("Optimized Resume Copy", opt_text, height=200)
                    
            # Portfolio Site
            if st.button("Generate AI Portfolio HTML Website", key="gen_port_btn"):
                with st.spinner("Assembling portfolio template..."):
                    p_file = generate_portfolio(st.session_state.resume_text, st.session_state.resume_skills)
                    if p_file and os.path.exists(p_file):
                        st.success("Website generated successfully!")
                        with open(p_file, "rb") as html_f:
                            st.download_button(
                                label="📥 Download Portfolio Website (HTML)",
                                data=html_f,
                                file_name="portfolio.html",
                                mime="text/html"
                            )
                            
            # PDF Report Download
            pdf_path = create_pdf(
                st.session_state.resume_score,
                st.session_state.resume_skills,
                st.session_state.resume_missing_skills
            )
            with open(pdf_path, "rb") as f:
                st.download_button(
                    label="📄 Download PDF Analytical Report",
                    data=f,
                    file_name="Resume_Report.pdf",
                    mime="application/pdf"
                )

        st.markdown("---")
        st.subheader("👥 Candidate Competitor Benchmarking")
        sample_resumes = [
            {"name": "Candidate A (System Architect)", "score": 85},
            {"name": "Candidate B (Junior Engineer)", "score": 60},
            {"name": "Candidate C (DevOps Lead)", "score": 72}
        ]
        ranked = rank_resumes(sample_resumes)
        for i, cand in enumerate(ranked, start=1):
            st.write(f"Rank {i}: **{cand['name']}** - Benchmark Score: `{cand['score']}/100`")

# ----------------- PAGE 3: COMPANY-SPECIFIC ATS OPTIMIZER -----------------
elif menu == "🏢 Company-Specific ATS Optimizer":
    st.markdown("<h1 class='gradient-title'>🏢 Company-Specific ATS Optimizer</h1>", unsafe_allow_html=True)
    
    target_company = st.selectbox(
        "Select Target Company",
        ["Google", "Microsoft", "Amazon", "Adobe", "Atlassian", "Oracle", "Walmart", "TCS", "Infosys"]
    )
    
    if not st.session_state.resume_text:
        st.warning("⚠️ Please upload your resume in the sidebar to review compatibility with company expectations.")
    else:
        with st.spinner(f"Analyzing expectations for {target_company}..."):
            comp_analysis = company_match_advanced(
                st.session_state.resume_skills,
                st.session_state.resume_text,
                target_company
            )
            
        # Display Metrics
        st.subheader(f"{target_company} Match Matrix")
        st.write(f"**ATS Compatibility Rating:** `{comp_analysis.get('score', 0)}%`")
        st.progress(int(comp_analysis.get('score', 0)))
        
        comp_col1, comp_col2 = st.columns(2)
        
        with comp_col1:
            st.subheader("🎯 Cultural & Hiring Bar Alignment")
            st.write(comp_analysis.get("cultural_feedback", "N/A"))
            
            st.subheader("📌 Missing Target Keywords")
            missing_kws = comp_analysis.get("missing_keywords", [])
            if missing_kws:
                st.write(", ".join(missing_kws))
            else:
                st.success("Your resume covers all standard keywords for this company!")
                
        with comp_col2:
            st.subheader("📝 Optimized Bullet Point Suggestions")
            st.write("Incorporate these tailored rewrites to match the engineering standards and metrics-focus of the company:")
            
            rewrites = comp_analysis.get("bullet_rewrites", [])
            if rewrites:
                for idx, rw in enumerate(rewrites, start=1):
                    with st.container(border=True):
                        st.markdown(f"**Rewrite #{idx}**")
                        st.markdown(f"❌ *Before:* {rw.get('before')}")
                        st.markdown(f"✅ *After:* {rw.get('after')}")
                        st.caption(f"💡 *Rationale:* {rw.get('reason')}")
            else:
                st.write("No custom bullet rewrites available. Use the text optimizer on the main tab for general polishing.")

# ----------------- PAGE 4: GITHUB PROFILE ANALYZER -----------------
elif menu == "💻 GitHub Profile Analyzer":
    st.markdown("<h1 class='gradient-title'>💻 GitHub Profile Analyzer</h1>", unsafe_allow_html=True)
    
    gh_col1, gh_col2 = st.columns([2, 3])
    
    with gh_col1:
        st.subheader("Profile Configuration")
        github_url = st.text_input(
            "Enter GitHub Profile URL or Username",
            placeholder="https://github.com/username",
            help="Provide the URL of the profile you wish to analyze."
        )
        
        pat_token = st.text_input(
            "GitHub Access Token (Optional)",
            type="password",
            placeholder="ghp_...",
            help="To avoid hitting GitHub's hourly public API limit (60 requests/hr), provide a Personal Access Token (PAT)."
        )
        
        analyze_btn = st.button("Start AI Profile Grading", use_container_width=True)
        
        if analyze_btn and github_url:
            username = gh.parse_github_username(github_url)
            if not username:
                st.error("Invalid GitHub URL or username pattern.")
            else:
                with st.spinner("Extracting profile statistics and repository lists..."):
                    try:
                        profile_data = gh.fetch_github_profile(username, pat_token)
                        analysis_res = gh.analyze_github_profile(profile_data)
                        
                        st.session_state.github_username = username
                        st.session_state.github_profile = profile_data
                        st.session_state.github_analysis = analysis_res
                        
                        # Save to database
                        db.save_github_record(
                            username,
                            analysis_res.get("github_score", 0),
                            profile_data.get("public_repos", 0),
                            list(profile_data.get("languages", {}).keys())[:3]
                        )
                        st.success("GitHub profile successfully graded!")
                    except Exception as e:
                        st.error(f"Failed to fetch profile. Reason: {str(e)}")
                        
    with gh_col2:
        if "github_analysis" in st.session_state:
            prof = st.session_state.github_profile
            analysis = st.session_state.github_analysis
            
            st.markdown(f"### Profile Summary: {prof.get('name')} (@{prof.get('username')})")
            st.write(f"*{prof.get('bio')}*")
            
            # Key statistics columns
            pcols = st.columns(4)
            pcols[0].metric("Repositories", prof.get("public_repos", 0))
            pcols[1].metric("Followers", prof.get("followers", 0))
            pcols[2].metric("Total Stars", prof.get("total_stars", 0))
            pcols[3].metric("Total Forks", prof.get("total_forks", 0))
            
            st.markdown("---")
            
            # Graded score card
            score = analysis.get("github_score", 0)
            st.markdown(f"#### 🏆 Profile Quality Score: `{score}/100`")
            st.progress(int(score))
            
            # Breakdown
            st.markdown("##### 📈 Criteria Breakdown")
            for crit, s_crit in analysis.get("breakdown", {}).items():
                st.write(f"• {crit}: **{s_crit}**")
                
            st.markdown("---")
            
            # Language Distribution Chart
            st.markdown("##### 📊 Top Coding Languages")
            langs = prof.get("languages", {})
            if langs:
                lang_df = pd.DataFrame({
                    "Language": list(langs.keys()),
                    "Repository Count": list(langs.values())
                })
                st.bar_chart(lang_df.set_index("Language"))
            else:
                st.write("No programming languages detected in non-forked repositories.")
                
            # Strengths, Weaknesses, Recommendations
            st.subheader("💡 AI Recommendations & Grading Details")
            
            st.markdown("**Strengths Detected:**")
            for strg in analysis.get("strengths", []):
                st.write(f"✅ {strg}")
                
            st.markdown("**Weaknesses or Gaps:**")
            for weak in analysis.get("weaknesses", []):
                st.write(f"❌ {weak}")
                
            st.markdown("**Actionable Improvements:**")
            for rec in analysis.get("recommendations", []):
                st.write(f"➜ {rec}")
                
            st.markdown("---")
            
            st.markdown("##### 📂 Evaluated Public Repositories (Top 5)")
            top_repos = prof.get("top_repos", [])
            if top_repos:
                df_repos = pd.DataFrame(top_repos)
                st.table(df_repos[["name", "language", "stars", "forks", "description"]])
            else:
                st.write("No active repositories identified.")
        else:
            st.info("Enter your GitHub URL and click analyze to load your profile scorecard, code language distribution, and repository reports.")

# ----------------- PAGE 5: AI MOCK INTERVIEW -----------------
elif menu == "💬 AI Mock Interview":
    st.markdown("<h1 class='gradient-title'>💬 AI Mock Interview Portal</h1>", unsafe_allow_html=True)
    
    int_col1, int_col2 = st.columns([2, 3])
    
    with int_col1:
        st.subheader("Configure Interview")
        interview_role = st.selectbox(
            "Target Interview Role",
            ["Software Engineer", "Data Scientist", "ML Engineer", "Product Manager", "Full Stack Developer"]
        )
        
        interview_type = st.selectbox(
            "Interview Stream",
            ["Technical", "HR", "Behavioral", "Resume-Based"]
        )
        
        gen_int_btn = st.button("Generate Target Questions", use_container_width=True)
        
        if gen_int_btn:
            with st.spinner("Formulating targeted questions..."):
                r_text = st.session_state.resume_text if st.session_state.resume_text else ""
                questions = mi.generate_mock_questions(r_text, interview_role, interview_type)
                
                # Reset interview session state
                st.session_state.mock_questions = questions
                st.session_state.mock_question_idx = 0
                st.session_state.mock_answers = {}
                st.session_state.mock_evaluations = {}
                st.session_state.mock_interview_active = True
                
        # Show interview navigation if active
        if st.session_state.mock_interview_active and st.session_state.mock_questions:
            st.markdown("---")
            st.subheader("Progress Navigation")
            idx = st.session_state.mock_question_idx
            q_count = len(st.session_state.mock_questions)
            st.write(f"Question **{idx + 1}** of **{q_count}**")
            
            nav_col1, nav_col2 = st.columns(2)
            with nav_col1:
                if st.button("◀ Previous", disabled=(idx == 0)):
                    st.session_state.mock_question_idx -= 1
                    st.rerun()
            with nav_col2:
                if st.button("Next ▶", disabled=(idx == q_count - 1)):
                    st.session_state.mock_question_idx += 1
                    st.rerun()
                    
            st.markdown("---")
            if st.button("🏁 Submit Completed Interview Record", use_container_width=True):
                # Calculate aggregate performance metrics
                evals = st.session_state.mock_evaluations.values()
                if evals:
                    avg_conf = sum(e.get("confidence_score", 0) for e in evals) / len(evals)
                    avg_comm = sum(e.get("communication_score", 0) for e in evals) / len(evals)
                    
                    qna_history = []
                    for i, q in enumerate(st.session_state.mock_questions):
                        qna_history.append({
                            "question": q,
                            "answer": st.session_state.mock_answers.get(i, "No answer provided"),
                            "feedback": st.session_state.mock_evaluations.get(i, {}).get("feedback", "N/A"),
                            "confidence": st.session_state.mock_evaluations.get(i, {}).get("confidence_score", 0),
                            "communication": st.session_state.mock_evaluations.get(i, {}).get("communication_score", 0)
                        })
                        
                    db.save_interview_record(
                        interview_role,
                        interview_type,
                        avg_conf,
                        avg_comm,
                        qna_history
                    )
                    st.success("Session saved successfully to the dashboard history!")
                    st.session_state.mock_interview_active = False
                    st.session_state.mock_questions = []
                else:
                    st.warning("Please evaluate at least one response before completing.")
                    
    with int_col2:
        if st.session_state.mock_interview_active and st.session_state.mock_questions:
            idx = st.session_state.mock_question_idx
            current_q = st.session_state.mock_questions[idx]
            
            with st.container(border=True):
                st.markdown(f"### Q{idx + 1}: {current_q}")
                
                # Fetch cached answer if exists
                existing_ans = st.session_state.mock_answers.get(idx, "")
                ans_input = st.text_area("Your Response", value=existing_ans, key=f"ans_area_{idx}", height=120)
                
                # Save answer on edit
                if ans_input != existing_ans:
                    st.session_state.mock_answers[idx] = ans_input
                    
                eval_btn = st.button("Evaluate Response", key=f"eval_btn_{idx}")
                
                if eval_btn:
                    with st.spinner("Reviewing response..."):
                        evaluation = mi.evaluate_mock_answer(
                            current_q,
                            ans_input,
                            interview_role,
                            interview_type
                        )
                        st.session_state.mock_evaluations[idx] = evaluation
                        st.rerun()
                        
                # Display individual feedback if evaluated
                if idx in st.session_state.mock_evaluations:
                    evaluation = st.session_state.mock_evaluations[idx]
                    st.markdown("#### Performance Evaluation")
                    
                    ecols = st.columns(2)
                    ecols[0].metric("Confidence score", f"{evaluation.get('confidence_score', 0)}/10")
                    ecols[1].metric("Communication Score", f"{evaluation.get('communication_score', 0)}/10")
                    
                    st.markdown("**Constructive Review:**")
                    st.write(evaluation.get("feedback", ""))
                    
                    st.markdown("**Suggested Model Reference Answer:**")
                    st.write(evaluation.get("model_answer", ""))
        else:
            # Interview session history
            st.subheader("Mock Interview Session History")
            history = db.get_interview_records()
            if history:
                for idx, record in enumerate(reversed(history[-5:]), start=1):
                    with st.expander(f"Session #{idx}: {record.get('role')} ({record.get('type')}) - {record.get('timestamp')}"):
                        st.write(f"• **Avg Confidence Score:** `{record.get('avg_confidence', 0)}/10`")
                        st.write(f"• **Avg Communication Score:** `{record.get('avg_communication', 0)}/10`")
                        st.markdown("---")
                        for qna in record.get("qna_history", []):
                            st.markdown(f"**Q:** {qna.get('question')}")
                            st.markdown(f"**A:** *{qna.get('answer')}*")
                            st.markdown(f"**Feedback:** {qna.get('feedback')}")
                            st.write(f"Scores -> Confidence: `{qna.get('confidence')}/10`, Communication: `{qna.get('communication')}/10`")
                            st.markdown("---")
            else:
                st.info("No mock interview session logs found. Complete and submit an interview session to display records.")

# ----------------- PAGE 6: RESUME VERSION COMPARISON -----------------
elif menu == "🔄 Resume Version Comparison":
    st.markdown("<h1 class='gradient-title'>🔄 Resume Version Comparison</h1>", unsafe_allow_html=True)
    
    st.write("Upload two versions of your resume to compare ATS compatibility, added/removed skills, accomplishments, and download comparison reports.")
    
    comp_col1, comp_col2 = st.columns(2)
    
    with comp_col1:
        st.subheader("Version A (Original)")
        file_a = st.file_uploader("Upload Original PDF Resume (A)", type=["pdf"], key="file_comp_a")
        
    with comp_col2:
        st.subheader("Version B (Updated)")
        file_b = st.file_uploader("Upload Updated PDF Resume (B)", type=["pdf"], key="file_comp_b")
        
    if file_a and file_b:
        compare_btn = st.button("Analyze & Compare Versions", use_container_width=True)
        
        if compare_btn:
            with st.spinner("Extracting text and comparing documents..."):
                # Save PDFs locally
                with open("temp_comp_a.pdf", "wb") as f:
                    f.write(file_a.getbuffer())
                with open("temp_comp_b.pdf", "wb") as f:
                    f.write(file_b.getbuffer())
                    
                text_a = extract_text("temp_comp_a.pdf")
                text_b = extract_text("temp_comp_b.pdf")
                
                skills_a = extract_skills(text_a)
                skills_b = extract_skills(text_b)
                
                score_a = calculate_score(skills_a, 16)
                score_b = calculate_score(skills_b, 16)
                
                analysis_res = rc.compare_resumes_logic(text_a, skills_a, text_b, skills_b)
                
                st.session_state.comp_name_a = file_a.name
                st.session_state.comp_name_b = file_b.name
                st.session_state.comp_score_a = score_a
                st.session_state.comp_score_b = score_b
                st.session_state.comp_analysis = analysis_res
                
                # Cleanup temp files
                if os.path.exists("temp_comp_a.pdf"):
                    os.remove("temp_comp_a.pdf")
                if os.path.exists("temp_comp_b.pdf"):
                    os.remove("temp_comp_b.pdf")
                    
        # Render Comparison Results
        if "comp_analysis" in st.session_state:
            st.markdown("---")
            st.subheader("📄 Side-by-Side Comparison Summary")
            
            an = st.session_state.comp_analysis
            
            rcols = st.columns(3)
            rcols[0].metric(
                f"Version A ({st.session_state.comp_name_a}) ATS Score", 
                f"{st.session_state.comp_score_a}/100"
            )
            rcols[1].metric(
                f"Version B ({st.session_state.comp_name_b}) ATS Score", 
                f"{st.session_state.comp_score_b}/100", 
                delta=f"{st.session_state.comp_score_b - st.session_state.comp_score_a:+#}"
            )
            rcols[2].metric("ATS Impact Level", an.get("ats_impact", "N/A"))
            
            diff_col1, diff_col2 = st.columns(2)
            
            with diff_col1:
                # Skill Differences
                st.subheader("➕ Added Core Skills")
                added = an.get("added_skills", [])
                if added:
                    st.write(", ".join(added))
                else:
                    st.write("No new skills identified in Version B.")
                    
                st.subheader("➖ Removed Core Skills")
                removed = an.get("removed_skills", [])
                if removed:
                    st.write(", ".join(removed))
                else:
                    st.write("No skills were removed in Version B.")
                    
            with diff_col2:
                # Detailed analysis
                st.subheader("🚀 Content Improvements (Achievements & Metrics)")
                for imp in an.get("key_improvements", []):
                    st.write(f"• {imp}")
                    
                st.subheader("⚠️ Critique on Removed Content")
                for crit in an.get("removed_elements_critique", []):
                    st.write(f"• {crit}")
                    
                st.subheader("📌 Suggested Next Steps")
                for step in an.get("next_steps", []):
                    st.write(f"• {step}")
                    
            st.markdown("---")
            # PDF Comparison Report Download
            rep_pdf = rc.generate_comparison_pdf_report(
                st.session_state.comp_name_a,
                st.session_state.comp_score_a,
                st.session_state.comp_name_b,
                st.session_state.comp_score_b,
                an
            )
            
            with open(rep_pdf, "rb") as html_f:
                st.download_button(
                    label="📥 Download Detailed Comparison Report (PDF)",
                    data=html_f,
                    file_name="Resume_Comparison_Report.pdf",
                    mime="application/pdf"
                )
    else:
        st.info("Upload both Version A (original) and Version B (updated) to run a comparative analytics session and generate PDF reports.")