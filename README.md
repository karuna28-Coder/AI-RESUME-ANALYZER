# AI Resume Analyzer & Professional Suite

A production-grade, interactive application built with **Streamlit** and **Gemini AI** designed to analyze, score, compare, and optimize developer resumes, simulate technical and behavioral interviews, and grade GitHub portfolios.

## 🚀 Key Features

1. **🏠 Executive Dashboard**
   - Health and completeness tracking across resume drafts.
   - Persistent scoring history showing ATS match trends and progress charts.
   - Interactive skill gaps and learning roadmaps.

2. **📄 Resume Analyzer & Optimizer**
   - Programmatically parses PDF text, extracts technical keywords, and benchmarks against developer cohorts.
   - Generates responsive heatmap visualizations.
   - Drafts AI cover letters and generates static personal HTML portfolio websites.
   - Matches resumes against user-provided Job Descriptions (JDs) with real-time feedback.

3. **🏢 Company-Specific ATS Optimizer**
   - Matches candidate profiles against expectations of top tech companies (**Google, Microsoft, Amazon, Adobe, Atlassian, Oracle, Walmart, TCS, Infosys**).
   - Simulates hiring bars and outlines cultural/Googlyness fits.
   - Suggests specific keywords and offers side-by-side **Before/After** bullet point rewrites.

4. **💻 GitHub Profile Analyzer**
   - Evaluates public contribution activities and repository qualities.
   - Summarizes primary programming language distributions in interactive charts.
   - Generates structured scorecards with actionable improvement tips.

5. **💬 AI Mock Interview Portal**
   - Conducts realistic **HR, Technical, Behavioral**, or **Resume-Based** interview sessions.
   - Grade and assess responses based on *Confidence* and *Communication* scores.
   - Logs completed interviews to check historical progress.

6. **🔄 Resume Version Comparison**
   - Compares two uploaded resume drafts side-by-side.
   - Details programmatic skill adjustments (Added/Removed/Retained).
   - Generates downloadable comprehensive PDF comparison reports.

---

## 🛠️ Local Setup & Installation

### 1. Prerequisites
Ensure you have **Python 3.10+** installed.

### 2. Clone and Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure API Key
Create a `.env` file in the root directory:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```

### 4. Run the Streamlit Application
```bash
streamlit run app.py
```

---

## ☁️ Deployment on Streamlit Community Cloud

When deploying to [Streamlit Community Cloud](https://streamlit.io/cloud):
1. Add `GEMINI_API_KEY` to the **Secrets** section of your dashboard settings:
   ```toml
   GEMINI_API_KEY = "your_gemini_api_key_here"
   ```
2. The application will read this secret key directly from the environment using `os.getenv("GEMINI_API_KEY")`.
