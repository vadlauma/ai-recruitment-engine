import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
import pickle

# Load jobs dataset
jobs = pd.read_csv("data/jobs.csv")

# Create TF-IDF vectorizer
vectorizer = TfidfVectorizer(stop_words="english")

# Train on Job Description column
vectorizer.fit(jobs["Job Description"].astype(str))

# Save trained model
with open("model/vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

print("Model trained and saved.")