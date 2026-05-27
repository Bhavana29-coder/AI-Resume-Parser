# AI Resume Parser & Job Matcher

## Project Overview
AI Resume Parser is a Machine Learning and NLP-based web application that analyzes resumes and compares them with job descriptions.

The system predicts resume category, calculates job match score, extracts technical skills, and recommends missing skills.

---

## Features
- Resume PDF parsing
- NLP text preprocessing
- Skill extraction
- Resume category prediction
- Resume-job similarity matching
- Missing skill recommendation
- Interactive Gradio web interface

---

## Technologies Used
- Python
- Scikit-learn
- Pandas
- NLTK
- PyMuPDF
- Gradio

---

## Machine Learning Workflow
1. Dataset Collection (Kaggle Resume Dataset)
2. Data Preprocessing
3. TF-IDF Feature Extraction
4. Logistic Regression Model Training
5. Model Evaluation
6. Resume Prediction & Matching

---

## Model Performance
Accuracy: 63.98%

---

## Project Structure
app.py → Main application  
train_model.py → Model training  
utils/ → Processing modules  
models/ → Saved trained models  
data/ → Resume dataset and sample resumes

---

## How to Run

### Install dependencies
pip install -r requirements.txt

### Train model
python train_model.py

### Run application
python app.py

---

## Output
- Predicted Resume Category
- Resume Match Score
- Extracted Skills
- Missing Skills