from utils.pdf_reader import extract_text_from_pdf
from utils.preprocess import preprocess_text
from utils.skill_extractor import extract_skills

resume_path = "data/resumes/resume.pdf"

raw_text = extract_text_from_pdf(resume_path)

clean_text = preprocess_text(raw_text)

skills = extract_skills(clean_text)

print("Extracted Skills:\n")

for skill in skills:
    print("-", skill)