import streamlit as st
from extractor import *

st.set_page_config(page_title="Smart Resume Analyzer", layout="wide")

# 🎨 FULL UI
st.markdown("""
<style>

/* ===== TEXT VISIBILITY FIX ===== */

/* Hero top text (SMART RESUME) */
.hero-top {
    color: black !important;
}

/* General text */
body, p, div, span {
    color: black !important;
}

/* Subheaders */
h3 {
    color: black !important;
}

/* Streamlit text elements */
[data-testid="stMarkdownContainer"] {
    color: black !important;
}

/* Labels like Name, Email */
strong {
    color: black !important;
}

/* Info / warning / error text */
.stAlert {
    color: black !important;
}

/* Fix metric text */
[data-testid="stMetricValue"] {
    color: black !important;
}

/* Fix small headings like "Missing Skills" */
h2, h4 {
    color: black !important;
}

/* ===== BACKGROUND ===== */
.stApp {
    background-color: #FFFDF5;
    background-image: radial-gradient(#000 1.2px, transparent 1.2px);
    background-size: 22px 22px;
}

/* remove header */
header {visibility: hidden;}

/* ===== TOP STRIP ===== */
.top-strip {
    background: #FF6B6B;
    color: black;
    font-weight: 900;
    padding: 10px;
    border-bottom: 4px solid black;
    text-align: center;
    letter-spacing: 2px;
}

/* ===== NAVBAR ===== */
.navbar {
    background: #FFFDF5;
    border-bottom: 4px solid black;
    padding: 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.logo {
    font-weight: 900;
    font-size: 28px;
    border: 4px solid black;
    padding: 5px 12px;
    background: #FFD93D;
    box-shadow: 6px 6px 0 black;
}

.btn {
    border: 4px solid black;
    padding: 10px 20px;
    background: #FF6B6B;
    font-weight: bold;
    box-shadow: 6px 6px 0 black;
}

/* ===== HERO ===== */
.hero {
    margin-top: 40px;
    padding: 40px;
}

.hero-top {
    display: inline-block;
    background: white;
    border: 4px solid black;
    padding: 15px 25px;
    font-size: 80px;   /* 🔥 bigger */
    font-weight: 900;
    box-shadow: 8px 8px 0 black;
    color: black !important;
}

.hero-main {
    margin-top: 20px;
    display: inline-block;
    background: #FFD93D;
    border: 4px solid black;
    padding: 40px;
    font-size: 120px;  /* 🔥 MUCH bigger */
    font-weight: 900;
    box-shadow: 12px 12px 0 black;
    transform: rotate(-3deg);
}
/* ===== SECTION ===== */
.section {
    margin-top: 60px;
    padding: 30px;
}

/* cards */
.card {
    background: white;
    border: 4px solid black;
    padding: 20px;
    box-shadow: 10px 10px 0 black;
    margin-bottom: 30px;
    color: black;
}

/* skill tags */
.tag {
    display: inline-block;
    padding: 6px 12px;
    margin: 6px;
    border: 3px solid black;
    background: #C4B5FD;
    font-weight: bold;
    box-shadow: 4px 4px 0 black;
}

/* inputs */
textarea, .stFileUploader {
    border: 4px solid black !important;
    box-shadow: 6px 6px 0 black !important;
}

/* progress */
.stProgress > div > div {
    background-color: #FF6B6B;
}

/* ===== ULTRA BIG FONT MODE ===== */

/* Upload + Job Description labels */
label {
    font-size: 26px !important;
    font-weight: 900 !important;
}

/* Section titles (Resume Details, Match Analysis) */
h3 {
    font-size: 40px !important;
    font-weight: 900 !important;
}

/* Name, Email, Skills labels */
strong {
    font-size: 24px !important;
    font-weight: 900 !important;
}

/* General text */
[data-testid="stMarkdownContainer"] p {
    font-size: 22px !important;
}

/* Match Score number (BIG BIG) */
[data-testid="stMetricValue"] {
    font-size: 70px !important;
    font-weight: 900 !important;
}

/* Matched / Missing Skills headings */
h4 {
    font-size: 30px !important;
    font-weight: 900 !important;
}

/* Skill tags */
.tag {
    font-size: 20px !important;
    padding: 8px 14px !important;
}

/* Result text (Good / Strong / Needs Improvement) */
[data-testid="stAlertContent"] {
    font-size: 28px !important;
    font-weight: 900 !important;
}

/* ===== FINAL VERDICT BOX ===== */

.verdict {
    margin-top: 20px;
    padding: 20px;
    border: 4px solid black;
    font-size: 32px;
    font-weight: 900;
    text-align: center;
    box-shadow: 8px 8px 0 black;
}

/* different colors */
.verdict.good {
    background: #FFD93D;
}

.verdict.strong {
    background: #6BCB77;
}

.verdict.bad {
    background: #FF6B6B;
}

</style>
""", unsafe_allow_html=True)

# ===== TOP STRIP =====
st.markdown('<div class="top-strip">★ NLP PROJECT • SMART RESUME ANALYZER • AIML ★</div>', unsafe_allow_html=True)

# ===== NAVBAR =====
st.markdown("""
<div class="navbar">
    <div class="logo">SRA</div>
    <div class="btn">AI TOOL</div>
</div>
""", unsafe_allow_html=True)

# ===== HERO =====
st.markdown("""
<div class="hero">
    <div class="hero-top">SMART RESUME</div><br>
    <div class="hero-main">ANALYZER</div>
</div>
""", unsafe_allow_html=True)

# ===== DESCRIPTION =====
st.markdown("""
<div class="card">
<b>ABOUT THIS PROJECT</b><br><br>

This system uses Natural Language Processing (NLP) to:

• Extract important information from resumes (Name, Email, Skills)<br>
• Process unstructured text data<br>
• Compare resume skills with job requirements<br>
• Generate a match score and identify missing skills<br>

This demonstrates real-world NLP techniques like tokenization, information extraction, and text matching.
</div>
""", unsafe_allow_html=True)

# ===== INPUT =====
st.markdown('<div class="section">', unsafe_allow_html=True)

uploaded_file = st.file_uploader("📄 Upload Resume (PDF)")
job_desc = st.text_area("💼 Paste Job Description")

# ===== EMPTY STATE =====
if not uploaded_file or not job_desc:
    st.info("Upload a resume and paste a job description to begin analysis.")

# ===== OUTPUT =====
if uploaded_file and job_desc:

    text = extract_text_from_pdf(uploaded_file)

    name = extract_name(text)
    email = extract_email(text)
    skills = extract_skills(text)

    score, matched, missing = match_skills(skills, job_desc)

    # CARD 1
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📄 Resume Details")

    st.write(f"**Name:** {name}")
    st.write(f"**Email:** {email}")

    st.write("**Skills:**")
    for s in skills:
        st.markdown(f'<span class="tag">{s}</span>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # CARD 2
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📊 Job Match Analysis")

    st.metric("Match Score", f"{score}%")
    st.progress(score / 100)

    st.write("**Matched Skills:**")
    for m in matched:
        st.markdown(f'<span class="tag">{m}</span>', unsafe_allow_html=True)

    st.write("**Missing Skills:**")
    for m in missing:
        st.markdown(f'<span class="tag">{m}</span>', unsafe_allow_html=True)

    # FINAL VERDICT
    if score > 75:
        st.markdown('<div class="verdict strong">STRONG CANDIDATE</div>', unsafe_allow_html=True)
    elif score > 50:
        st.markdown('<div class="verdict good">GOOD CANDIDATE</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="verdict bad">NEEDS IMPROVEMENT</div>', unsafe_allow_html=True)

    # CLOSE CARD
    st.markdown('</div>', unsafe_allow_html=True)
