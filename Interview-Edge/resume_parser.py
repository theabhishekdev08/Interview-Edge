import re
import io
import spacy
from pdfminer.high_level import extract_text as pdf_extract_text
from docx import Document


nlp = spacy.load("en_core_web_sm")


TECH_SKILLS = [
    "python", "java", "c++", "javascript", "react", "node.js",
    "django", "flask", "sql", "mysql", "mongodb",
    "aws", "azure", "docker", "git",
    "machine learning", "data science", "nlp",
    "pandas", "numpy", "tensorflow", "keras", "sqlite"
]


TECH_SKILLS = [skill.lower() for skill in TECH_SKILLS]


def extract_text(uploaded_file):
    try:
        if uploaded_file.type == "application/pdf":
            file_bytes = uploaded_file.read()
            return pdf_extract_text(io.BytesIO(file_bytes)) or ""

        elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
            doc = Document(uploaded_file)
            return "\n".join([p.text for p in doc.paragraphs]) or ""

    except Exception as e:
        return ""

    return ""


def extract_name(text):
    lines = text.split("\n")

    
    lines = [line.strip() for line in lines if line.strip()]

    
    for line in lines:
        match = re.search(r"Name\s*[:\-]\s*(.*)", line, re.IGNORECASE)

        if match:
            possible_name = match.group(1).strip()

            if len(possible_name.split()) <= 4:
                return possible_name

    
    for line in lines[:8]:

        
        skip_words = [
            "resume",
            "curriculum vitae",
            "email",
            "phone",
            "contact",
            "objective",
            "summary",
            "@",
            "github",
            "linkedin"
        ]

        if any(word in line.lower() for word in skip_words):
            continue

        
        cleaned = re.sub(r"[^A-Za-z\s]", "", line).strip()

        words = cleaned.split()

        
        if 2 <= len(words) <= 4:

            
            if all(word[0].isupper() for word in words if word):
                return cleaned

    return "Name Not Found"


def extract_email(text):
    match = re.search(r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}", text)
    return match.group(0) if match else "Not Found"


def extract_phone(text):
    match = re.search(r"(\+?\d[\d\s\-]{8,15})", text)
    return match.group(0) if match else "Not Found"


def extract_skills(text):
    text = text.lower()

    found_skills = set()

    for skill in TECH_SKILLS:
        if skill in text:
            found_skills.add(skill)

    return list(found_skills)


def extract_education(text):
    degrees = re.findall(r"(B\.Tech|M\.Tech|BSc|MSc|MBA|PhD)", text, re.I)
    return list(set(degrees))


def extract_experience(text):
    years = re.findall(r"\b(20\d{2}|19\d{2})\b", text)

    if len(years) >= 2:
        try:
            exp = max(map(int, years)) - min(map(int, years))
            return f"{exp} years"
        except:
            return "0 years"

    return "0 years"


def calculate_score(skills, experience, education):
    score = 0


    score += len(skills) * 5

    
    try:
        exp = int(experience.split()[0])
        score += exp * 10
    except:
        pass

    
    score += len(education) * 5

    return min(score, 100)