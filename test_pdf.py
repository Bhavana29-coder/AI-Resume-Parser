from utils.pdf_reader import extract_text_from_pdf

resume_path = "data/resumes/resume.pdf"

text = extract_text_from_pdf(resume_path)

print(text)