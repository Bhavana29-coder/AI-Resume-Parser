import gradio as gr

from utils.predictor import predict_category
from utils.pdf_reader import extract_text_from_pdf
from utils.preprocess import preprocess_text
from utils.skill_extractor import extract_skills
from utils.similarity import calculate_similarity
from utils.recommender import get_missing_skills


def analyze_resume(resume_file, job_description):

    
    # Extract resume text
    raw_resume = extract_text_from_pdf(resume_file.name)
    
    # Predict category
    
    predicted_category = predict_category(raw_resume)

    # Preprocess texts
    clean_resume = preprocess_text(raw_resume)
    clean_jd = preprocess_text(job_description)

    # Extract skills
    resume_skills = extract_skills(clean_resume)

    # Similarity score
    score = calculate_similarity(
        clean_resume,
        clean_jd
    )

    # Missing skills
    missing_skills = get_missing_skills(
        clean_resume,
        clean_jd
    )

    # Return outputs
    return (
    predicted_category,
    f"{score}%",
    ", ".join(resume_skills),
    ", ".join(missing_skills)
)


app = gr.Interface(
    fn=analyze_resume,

    inputs=[
        gr.File(label="Upload Resume PDF"),
        gr.Textbox(
            lines=10,
            label="Paste Job Description"
        )
    ],

    outputs=[
        gr.Textbox(label="Resume Match Score"),
        gr.Textbox(label="Extracted Skills"),
        gr.Textbox(label="Missing Skills")
    ],

    title="AI Resume Parser & Job Matcher",

    description="Upload a resume and compare it with a job description using NLP and Machine Learning."
)

app.launch()
