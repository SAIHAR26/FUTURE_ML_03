import streamlit as st
import pandas as pd
import re
import matplotlib.pyplot as plt
import pdfplumber
import docx

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ------------------------------------------------
# PAGE SETTINGS
# ------------------------------------------------
st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)

# ------------------------------------------------
# TITLE
# ------------------------------------------------
st.title("📄 AI Resume Screening System")

st.markdown(
    """
Upload your resume and compare it with a job role using AI-powered resume analysis.
"""
)

# ------------------------------------------------
# SIDEBAR
# ------------------------------------------------
st.sidebar.title("⚙ Settings")

selected_role = st.sidebar.selectbox(
    "Select Job Role",
    [
        "Python Developer",
        "Data Scientist",
        "Machine Learning Engineer",
        "Frontend Developer",
        "Backend Developer",
        "Cybersecurity Analyst",
        "Cloud Engineer"
    ]
)

# ------------------------------------------------
# JOB ROLE REQUIREMENTS
# ------------------------------------------------
job_roles = {
    "Python Developer": [
        "python", "django", "flask", "sql", "api", "git"
    ],

    "Data Scientist": [
        "python", "machine learning", "pandas", "numpy", "data analysis", "statistics"
    ],

    "Machine Learning Engineer": [
        "python", "tensorflow", "pytorch", "machine learning", "deep learning", "nlp"
    ],

    "Frontend Developer": [
        "html", "css", "javascript", "react", "ui", "bootstrap"
    ],

    "Backend Developer": [
        "nodejs", "express", "sql", "mongodb", "api", "backend"
    ],

    "Cybersecurity Analyst": [
        "network security", "ethical hacking", "linux", "firewall", "cybersecurity"
    ],

    "Cloud Engineer": [
        "aws", "azure", "docker", "kubernetes", "cloud", "devops"
    ]
}

required_skills = job_roles[selected_role]

# ------------------------------------------------
# FILE UPLOAD
# ------------------------------------------------
st.subheader("📤 Upload Resume")

uploaded_file = st.file_uploader(
    "Upload PDF or DOCX Resume",
    type=["pdf", "docx"]
)

# ------------------------------------------------
# TEXT CLEANING
# ------------------------------------------------
def clean_text(text):

    text = text.lower()

    text = re.sub(r'[^a-zA-Z ]', ' ', text)

    text = text.replace('\n', ' ')

    return text

# ------------------------------------------------
# PDF READER
# ------------------------------------------------
def extract_pdf(file):

    text = ""

    with pdfplumber.open(file) as pdf:

        for page in pdf.pages:

            extracted = page.extract_text()

            if extracted:
                text += extracted

    return text

# ------------------------------------------------
# DOCX READER
# ------------------------------------------------
def extract_docx(file):

    doc = docx.Document(file)

    text = ""

    for para in doc.paragraphs:

        text += para.text + "\n"

    return text

# ------------------------------------------------
# ANALYZE BUTTON
# ------------------------------------------------
if uploaded_file is not None:

    # Detect file type
    if uploaded_file.name.endswith('.pdf'):

        resume_text = extract_pdf(uploaded_file)

    else:

        resume_text = extract_docx(uploaded_file)

    cleaned_resume = clean_text(resume_text)

    # ------------------------------------------------
    # SHOW EXTRACTED TEXT
    # ------------------------------------------------
    with st.expander("📃 View Extracted Resume Text"):

        st.write(resume_text[:3000])

    # ------------------------------------------------
    # MATCHING
    # ------------------------------------------------
    skills_text = " ".join(required_skills)

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform([
        cleaned_resume,
        skills_text
    ])

    similarity = cosine_similarity(vectors[0:1], vectors[1:2])

    match_score = round(similarity[0][0] * 100, 2)

    # ------------------------------------------------
    # SKILL ANALYSIS
    # ------------------------------------------------
    found_skills = []
    missing_skills = []

    for skill in required_skills:

        if skill.lower() in cleaned_resume:
            found_skills.append(skill)

        else:
            missing_skills.append(skill)

    # ------------------------------------------------
    # RESULTS
    # ------------------------------------------------
    st.markdown("---")

    st.subheader("📊 Resume Analysis Result")

    # Score card
    if match_score >= 80:
        st.success(f"🔥 Resume Match Score: {match_score}%")

    elif match_score >= 60:
        st.warning(f"⚡ Resume Match Score: {match_score}%")

    else:
        st.error(f"❌ Resume Match Score: {match_score}%")

    # ------------------------------------------------
    # PROGRESS BAR
    # ------------------------------------------------
    st.progress(int(match_score))

    # ------------------------------------------------
    # SKILLS FOUND
    # ------------------------------------------------
    st.subheader("✅ Matching Skills")

    if found_skills:

        for skill in found_skills:
            st.success(skill)

    else:
        st.warning("No matching skills found")

    # ------------------------------------------------
    # MISSING SKILLS
    # ------------------------------------------------
    st.subheader("❌ Missing Skills")

    if missing_skills:

        for skill in missing_skills:
            st.error(skill)

    else:
        st.success("No missing skills")

    # ------------------------------------------------
    # PIE CHART
    # ------------------------------------------------
    st.subheader("📈 Skill Match Overview")

    matched = len(found_skills)
    missing = len(missing_skills)

    fig, ax = plt.subplots(figsize=(5, 5))

    ax.pie(
        [matched, missing],
        labels=["Matched", "Missing"],
        autopct='%1.1f%%'
    )

    st.pyplot(fig)

    # ------------------------------------------------
    # FINAL RECOMMENDATION
    # ------------------------------------------------
    st.subheader("🤖 AI Recommendation")

    if match_score >= 80:

        st.success(
            "Excellent match for this role. Your resume aligns very well with the selected job profile."
        )

    elif match_score >= 60:

        st.warning(
            "Good profile. Adding more role-specific skills can improve your chances."
        )

    else:

        st.error(
            "Your resume currently lacks several important skills required for this role."
        )

    # ------------------------------------------------
    # RESUME IMPROVEMENT TIPS
    # ------------------------------------------------
    st.markdown("---")

    st.subheader("🛠 Skills Recommended For This Role")

    recommendation_text = {
        "Python Developer": [
            "Add Python projects",
            "Mention APIs and backend development",
            "Include SQL and Git skills",
            "Add Flask or Django experience"
        ],

        "Data Scientist": [
            "Add Machine Learning projects",
            "Mention Pandas, NumPy, and Statistics",
            "Include data visualization tools",
            "Add Kaggle or analytics projects"
        ],

        "Machine Learning Engineer": [
            "Include Deep Learning projects",
            "Mention TensorFlow or PyTorch",
            "Add NLP or AI experience",
            "Show model deployment knowledge"
        ],

        "Frontend Developer": [
            "Add React projects",
            "Mention JavaScript and CSS",
            "Include responsive UI skills",
            "Show portfolio website links"
        ],

        "Backend Developer": [
            "Mention APIs and databases",
            "Add Node.js or Express experience",
            "Include authentication systems",
            "Show backend project architecture"
        ],

        "Cybersecurity Analyst": [
            "Mention Linux and networking",
            "Add ethical hacking knowledge",
            "Include security certifications",
            "Show vulnerability analysis skills"
        ],

        "Cloud Engineer": [
            "Add AWS or Azure projects",
            "Mention Docker and Kubernetes",
            "Include DevOps workflows",
            "Show cloud deployment experience"
        ]
    }

    for tip in recommendation_text[selected_role]:

        st.info(tip)

    # ------------------------------------------------
    # ATS SCORE EXPLANATION
    # ------------------------------------------------
    st.markdown("---")

    st.subheader("📌 ATS Resume Analysis")

    st.write(f"""
    Your resume was analyzed based on:

    - Matching technical skills
    - Job-role keywords
    - Resume relevance
    - Skill overlap with industry expectations

    Current ATS Match Score: {match_score}%
    """)

# ------------------------------------------------
# FOOTER
# ------------------------------------------------
st.markdown("---")

st.caption("Built using Python, Streamlit, NLP, and Machine Learning")