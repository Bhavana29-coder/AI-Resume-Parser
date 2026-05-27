from utils.pdf_reader import extract_text_from_pdf
from utils.preprocess import preprocess_text
from utils.recommender import get_missing_skills

resume_path = "data/resumes/resume.pdf"

raw_resume = extract_text_from_pdf(resume_path)

clean_resume = preprocess_text(raw_resume)

job_description = """
Looking for a Data Analyst skilled in Python,
SQL, Power BI, Tableau, Excel,
machine learning, pandas, numpy,
statistics, and data visualization.
"""

clean_jd = preprocess_text(job_description)

missing_skills = get_missing_skills(
    clean_resume,
    clean_jd
)

print("Missing Skills:\n")

for skill in missing_skills:
    print("-", skill)