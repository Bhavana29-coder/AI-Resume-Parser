import re
import nltk

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

stop_words = set(stopwords.words("english"))

lemmatizer = WordNetLemmatizer()


def preprocess_text(text):

    # Convert to lowercase
    text = text.lower()

    # Remove special characters and numbers
    text = re.sub(r'[^a-zA-Z\s]', '', text)

    # Tokenization
    words = text.split()

    # Remove stopwords + lemmatization
    cleaned_words = []

    for word in words:

        if word not in stop_words:

            lemma_word = lemmatizer.lemmatize(word)

            cleaned_words.append(lemma_word)

    # Join words again
    cleaned_text = " ".join(cleaned_words)

    return cleaned_text