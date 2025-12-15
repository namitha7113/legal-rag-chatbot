import pickle
import math
from collections import Counter
from ingest import chunks

def text_to_vector(text):
    words = text.lower().split()
    return Counter(words)

def cosine_similarity(v1, v2):
    intersection = set(v1.keys()) & set(v2.keys())
    numerator = sum(v1[x] * v2[x] for x in intersection)

    sum1 = sum(v1[x] ** 2 for x in v1.keys())
    sum2 = sum(v2[x] ** 2 for x in v2.keys())
    denominator = math.sqrt(sum1) * math.sqrt(sum2)

    return numerator / denominator if denominator else 0.0

vectors = [text_to_vector(chunk) for chunk in chunks]

with open("vectors.pkl", "wb") as f:
    pickle.dump(vectors, f)

with open("chunks.pkl", "wb") as f:
    pickle.dump(chunks, f)

print("✅ Text vectors created successfully (pure Python)")
