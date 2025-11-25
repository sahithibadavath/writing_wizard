"""Train a simple sentiment model and save pipeline to model/sentiment_pipeline.joblib

This uses a tiny toy dataset for demonstration. For real use, replace with
proper labeled data (movie reviews, tweets, etc.).
"""
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from joblib import dump

SAMPLE_TEXTS = [
    ("I loved the movie, it was fantastic and exciting", 1),
    ("What a terrible experience, I hated it", 0),
    ("It was okay, not the best but not the worst", 0),
    ("Absolutely wonderful — brilliant acting and story", 1),
    ("I will never recommend this to anyone", 0),
    ("A delightful watch with heart and humor", 1),
    ("Mediocre plot but the visuals were good", 0),
    ("Terrible screenplay; the characters were dull", 0),
    ("I really enjoyed it, pleasantly surprised", 1),
]

def train_and_save(path="model/sentiment_pipeline.joblib"):
    texts = [t for t, _ in SAMPLE_TEXTS]
    labels = [l for _, l in SAMPLE_TEXTS]

    pipe = make_pipeline(
        TfidfVectorizer(stop_words="english", ngram_range=(1,2), max_features=5000),
        LogisticRegression(max_iter=1000)
    )

    pipe.fit(texts, labels)

    os.makedirs(os.path.dirname(path), exist_ok=True)
    dump(pipe, path)
    print(f"Saved trained pipeline to {path}")


if __name__ == "__main__":
    train_and_save()
