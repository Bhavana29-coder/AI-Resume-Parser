import pickle
from utils.preprocess import preprocess_text


with open("models/model.pkl", "rb") as f:
    model = pickle.load(f)

with open("models/vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)


def predict_category(resume_text):

    clean_text = preprocess_text(resume_text)

    vector = vectorizer.transform([clean_text])

    prediction = model.predict(vector)[0]

    return prediction