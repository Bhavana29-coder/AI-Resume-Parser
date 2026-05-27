from utils.pdf_reader import extract_text_from_pdf
from utils.preprocess import preprocess_text

resume_path = "data/resumes/resume.pdf"

raw_text = extract_text_from_pdf(resume_path)

clean_text = preprocess_text(raw_text)

print(clean_text)