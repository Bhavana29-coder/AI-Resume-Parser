from utils.pdf_reader import extract_text_from_pdf
from utils.preprocess import preprocess_text
from utils.similarity import calculate_similarity

resume_path = "data/resumes/resume.pdf"

raw_resume = extract_text_from_pdf(resume_path)

clean_resume = preprocess_text(raw_resume)

job_description = """
Looking for a Data Analyst skilled in Python,
SQL, Power BI, machine learning, pandas,
numpy, and data visualization.
"""

clean_jd = preprocess_text(job_description)

score = calculate_similarity(clean_resume, clean_jd)

print(f"Resume Match Score: {score}%")
