import pdfplumber
import spacy
import re

nlp = spacy.load("en_core_web_sm")

skills_list = [
    "python", "java", "c++", "machine learning", "deep learning",
    "data analysis", "sql", "excel", "pandas", "numpy",
    "tensorflow", "keras", "nlp", "computer vision",
    "power bi", "tableau", "statistics"
]

def extract_text_from_pdf(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text += page.extract_text()
    return text

def extract_name(text):
    lines = text.strip().split('\n')

    blacklist = ["python", "java", "developer", "engineer"]

    for line in lines[:5]:
        words = line.strip().split()

        if 1 < len(words) <= 4:
            valid = True

            for w in words:
                if w.lower() in blacklist:
                    valid = False

            if valid:
                # convert to proper case
                return line.strip().title()

    return "Not Found"
def extract_email(text):
    match = re.search(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]+', text)
    return match.group(0) if match else "Not Found"

def extract_skills(text):
    text = text.lower()
    found_skills = set()

    for skill in skills_list:
        if skill in text:
            found_skills.add(skill)

    return list(found_skills)

def match_skills(resume_skills, job_text):
    job_text = job_text.lower()

    job_skills = []
    for skill in skills_list:
        if skill in job_text:
            job_skills.append(skill)

    matched = list(set(resume_skills) & set(job_skills))
    missing = list(set(job_skills) - set(resume_skills))

    if len(job_skills) == 0:
        score = 0
    else:
        score = int((len(matched) / len(job_skills)) * 100)

    return score, matched, missing

def get_recommendation(score):
    if score > 75:
        return "Strong candidate"
    elif score > 50:
        return "Good candidate"
    else:
        return "Needs improvement"