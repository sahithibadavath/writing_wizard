import re
from collections import Counter

_token_re = re.compile(r"\b[a-zA-Z']{2,}\b")

def word_count(text: str) -> int:
    return len(text.split())

def simple_keywords(text: str, topn: int = 5, stopwords=None):
    if stopwords is None:
        stopwords = set()
    words = [w.lower() for w in _token_re.findall(text)]
    words = [w for w in words if w not in stopwords]
    counts = Counter(words)
    return [w for w, _ in counts.most_common(topn)]
