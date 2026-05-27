import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

from utils.preprocess import preprocess_text


# Load dataset
df = pd.read_csv("data/dataset/Resume/Resume.csv")

print("Dataset Loaded Successfully")
print(df.head())


# Check columns
print("\nColumns:")
print(df.columns)


# Clean resumes
df["clean_resume"] = df["Resume_str"].apply(preprocess_text)


# Features and labels
X = df["clean_resume"]
y = df["Category"]


# TF-IDF feature extraction
vectorizer = TfidfVectorizer(max_features=5000)

X_vectorized = vectorizer.fit_transform(X)


# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X_vectorized,
    y,
    test_size=0.2,
    random_state=42
)


# Train model
model = LogisticRegression(max_iter=1000)

model.fit(X_train, y_train)


# Predictions
predictions = model.predict(X_test)


# Accuracy
accuracy = accuracy_score(y_test, predictions)

print(f"\nModel Accuracy: {accuracy * 100:.2f}%")


# Classification report
print("\nClassification Report:")
print(classification_report(y_test, predictions))


# Save model
with open("models/model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("models/vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

print("\nModel saved successfully!")